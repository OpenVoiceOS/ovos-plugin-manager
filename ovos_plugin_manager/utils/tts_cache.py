import hashlib
import json
import os
from os.path import join, isdir
import shutil
import threading
from pathlib import Path
from stat import S_ISREG, ST_MTIME, ST_MODE, ST_SIZE

from ovos_config.locations import get_xdg_cache_save_path
from ovos_utils.file_utils import get_cache_directory as get_tmp_cache_dir
from ovos_utils.log import LOG


def hash_sentence(sentence: str):
    """MD5 hex digest of `sentence`, used as the cache file name."""
    return hashlib.md5(sentence.encode("utf-8", "ignore")).hexdigest()


def hash_from_path(path: Path) -> str:
    """File name of `path` without its last suffix.

    No hashing occurs: cached TTS files are already named by their hash.
    """
    return path.with_suffix('').name


def mb_to_bytes(size):
    """Convert megabytes to bytes."""
    return size * 1024 * 1024


def _get_cache_entries(directory):
    """Yield ``(modification time, size, path)`` for each regular file in `directory`."""
    entries = (os.path.join(directory, fn) for fn in os.listdir(directory))
    entries = ((os.stat(path), path) for path in entries)

    # leave only regular files, insert modification date
    return ((stat[ST_MTIME], stat[ST_SIZE], path)
            for stat, path in entries if S_ISREG(stat[ST_MODE]))


def _delete_oldest(entries, bytes_needed):
    """Delete the oldest files until more than `bytes_needed` are freed; return the deleted paths."""
    deleted_files = []
    space_freed = 0
    for moddate, fsize, path in sorted(entries):
        try:
            os.remove(path)
            space_freed += fsize
            deleted_files.append(path)
        except Exception:
            pass

        if space_freed > bytes_needed:
            break  # deleted enough!

    return deleted_files


def curate_cache(directory, min_free_percent=5.0, min_free_disk=50):
    """Delete the oldest files of `directory` when the disk is low on space.

    Files are deleted only when the free space is below both limits.

    Args:
        directory (str): cache directory; every file in it can be deleted
        min_free_percent (float): percentage (0.0-100.0) of the drive to keep free
        min_free_disk (float): disk space to keep free, in MB

    Returns:
        list: the deleted paths
    """
    deleted_files = []

    if not isdir(directory):
        raise NotADirectoryError(directory)

    space = shutil.disk_usage(directory)
    percent_free = space.free * 100 / space.total
    min_free_disk = mb_to_bytes(min_free_disk)

    if percent_free < min_free_percent and space.free < min_free_disk:
        LOG.info('Low diskspace detected, cleaning cache')
        bytes_needed = (min_free_percent - percent_free) / 100.0 * space.total
        bytes_needed = int(bytes_needed + 1.0)

        deleted_files = _delete_oldest(_get_cache_entries(directory), bytes_needed)

    return deleted_files


class AudioFile:
    def __init__(self, cache_dir: Path, sentence_hash: str, file_type: str):
        self.name = f"{sentence_hash}.{file_type}"
        if isinstance(cache_dir, str):
            cache_dir = Path(cache_dir)
        self.path = cache_dir.joinpath(self.name)
        self.audio_data = None

    def save(self, audio: bytes):
        """Write `audio` to the cache file; a failure is logged, not raised."""
        try:
            self.audio_data = audio
            with open(self.path, "wb") as audio_file:
                audio_file.write(audio)
        except Exception:
            LOG.exception(f"Failed to write {self.name} to cache")

    def load(self):
        """Load audio data from cached file."""
        if self.path.exists():
            try:
                with open(self.path, "rb") as audio:
                    self.audio_data = audio.read()
            except Exception:
                LOG.exception(f"Failed to read {self.name} audio data from cache")
        return self.audio_data

    def exists(self):
        """True when the file has content: an engine that fails can leave an empty file."""
        return self.path.is_file() and self.path.stat().st_size > 0

    def __str__(self):
        return str(self.path)


class PhonemeFile:
    def __init__(self, cache_dir: Path, sentence_hash: str):
        self.name = f"{sentence_hash}.pho"
        if isinstance(cache_dir, str):
            cache_dir = Path(cache_dir)
        self.path = cache_dir.joinpath(self.name)
        self.phonemes = None

    def load(self):
        """Load phonemes from cache file."""
        if self.path.exists():
            try:
                with open(self.path) as phoneme_file:
                    phonemes = phoneme_file.read().strip()
                self.phonemes = json.loads(phonemes)
            except Exception:
                LOG.exception(f"Failed to read {self.name} phonemes from cache")
        return self.phonemes

    def save(self, phonemes):
        """Write `phonemes` as JSON to the cache file; a failure is logged, not raised."""
        self.phonemes = phonemes
        try:
            rec = json.dumps(phonemes)
            with open(self.path, "w") as phoneme_file:
                phoneme_file.write(rec)
        except Exception:
            LOG.error(f"Failed to write {self.name} to cache")

    def exists(self):
        return self.path.exists()

    def __str__(self):
        return str(self.path)


class TextToSpeechCache:
    """Persistent and temporary cache of one TTS voice."""

    def __init__(self, tts_config, tts_name, audio_file_type):
        self.config = tts_config
        self.tts_name = tts_name
        self.audio_file_type = audio_file_type

        persistent_cache = self.config.get("preloaded_cache") or \
                           join(get_xdg_cache_save_path(), tts_name)
        tmp_cache = get_tmp_cache_dir(f"tts/{tts_name}")
        os.makedirs(tmp_cache, exist_ok=True)
        os.makedirs(persistent_cache, exist_ok=True)

        self.persistent_cache_dir = Path(persistent_cache)
        self.temporary_cache_dir = Path(tmp_cache)
        self.cached_sentences = {}
        # curate cache if disk usage is above min %
        self.min_free_percent = self.config.get("min_free_percent", 75)
        # save to permanent cache settings
        self.persist = self.config.get("persist_cache", False)
        # only persist if utterance is spoken >= N times
        self.persist_thresh = self.config.get("persist_thresh", 1)
        self._sentence_count = {}
        self._lock = threading.Lock()
        self.load_persistent_cache()

    def __contains__(self, sha):
        """The cache contains a SHA if it knows of it and it exists on disk."""
        if sha not in self.cached_sentences:
            return False  # Doesn't know of it
        else:
            # Audio file must exist, phonemes are optional.
            audio, phonemes = self.cached_sentences[sha]
            return (audio.exists() and
                    (phonemes is None or phonemes.exists()))

    def load_persistent_cache(self):
        """Register the files that are already in the persistent cache directory, e.g. pre-recorded audio."""
        if self.persistent_cache_dir is not None:
            self._load_existing_audio_files()
            self._load_existing_phoneme_files()
            LOG.info("Persistent TTS cache files loaded successfully.")

    def _load_existing_audio_files(self):
        """Find the TTS audio files already in the persistent cache."""
        glob_pattern = "*." + self.audio_file_type
        for file_path in self.persistent_cache_dir.glob(glob_pattern):
            sentence_hash = file_path.name.split(".")[0]
            audio_file = self.define_audio_file(sentence_hash, persistent=True)
            self.cached_sentences[sentence_hash] = audio_file, None

    def _load_existing_phoneme_files(self):
        """Register the phoneme files of the persistent cache that have a matching audio file."""
        for file_path in self.persistent_cache_dir.glob("*.pho"):
            sentence_hash = file_path.name.split(".")[0]
            cached_sentence = self.cached_sentences.get(sentence_hash)
            if cached_sentence is not None:
                audio_file = cached_sentence[0]
                phoneme_file = self.define_phoneme_file(sentence_hash, persistent=True)
                self.cached_sentences[sentence_hash] = audio_file, phoneme_file

    def clear(self):
        """Remove all files from the temporary cache."""
        for cache_file_path in self.temporary_cache_dir.iterdir():
            if cache_file_path.is_dir():
                for sub_path in cache_file_path.iterdir():
                    if sub_path.is_file():
                        sub_path.unlink()
            elif cache_file_path.is_file():
                cache_file_path.unlink()

    def curate(self):
        """Remove cache data if disk space is running low."""
        try:
            files_removed = curate_cache(str(self.temporary_cache_dir),
                                         min_free_percent=self.min_free_percent)
        except NotADirectoryError:
            LOG.info("Nothing to curate")
            return
        for path in files_removed:
            sentence_hash = hash_from_path(Path(path))
            entry = self.cached_sentences.get(sentence_hash)
            # an entry that moved to the persistent cache no longer uses the file
            if entry and Path(path) in (f.path for f in entry if f is not None):
                del self.cached_sentences[sentence_hash]

    def define_audio_file(self, sentence_hash: str, persistent=False) -> AudioFile:
        """Build an instance of an object representing an audio file."""
        if persistent or self._should_persist(sentence_hash):
            audio_file = AudioFile(
                self.persistent_cache_dir, sentence_hash, self.audio_file_type
            )
        else:
            audio_file = AudioFile(
                self.temporary_cache_dir, sentence_hash, self.audio_file_type
            )
        return audio_file

    def define_phoneme_file(self, sentence_hash: str, persistent=False) -> PhonemeFile:
        """Build an instance of an object representing an phoneme file."""
        # the audio file of the same utterance already counted it
        if persistent or (self.persist and self._sentence_count.get(sentence_hash, 0) >= self.persist_thresh):
            phoneme_file = PhonemeFile(self.persistent_cache_dir, sentence_hash)
        else:
            phoneme_file = PhonemeFile(self.temporary_cache_dir, sentence_hash)
        return phoneme_file

    def count_use(self, sentence_hash: str):
        """Count a use of a cached sentence; copy its files to the persistent cache at `persist_thresh`.

        The temporary files stay, because earlier results can still name them.
        The entry changes to the persistent paths only when every copy succeeded.
        """
        if not self.persist:
            return
        with self._lock:
            audio_file, phoneme_file = self.cached_sentences[sentence_hash]
            if audio_file.path.parent == self.persistent_cache_dir:
                return
            count = self._sentence_count.get(sentence_hash, 0) + 1
            self._sentence_count[sentence_hash] = count
            if count < self.persist_thresh:
                return
            cached_files = [f for f in (phoneme_file, audio_file) if f is not None]
            try:
                targets = [self._copy_to_persistent(f) for f in cached_files]
            except OSError:
                LOG.exception(f"Failed to copy {sentence_hash} to the persistent TTS cache")
                return
            for cached_file, target in zip(cached_files, targets):
                cached_file.path = target

    def _copy_to_persistent(self, cached_file) -> Path:
        """Copy a cache file to the persistent directory; a failure leaves no partial file."""
        target = self.persistent_cache_dir / cached_file.name
        partial = target.with_name(target.name + ".part")
        try:
            shutil.copy2(cached_file.path, partial)
            os.replace(partial, target)
        except OSError:
            partial.unlink(missing_ok=True)
            raise
        return target

    def _should_persist(self, sentence_hash: str):
        if self.persist:
            if sentence_hash not in self._sentence_count:
                self._sentence_count[sentence_hash] = 0
            self._sentence_count[sentence_hash] += 1
            if self._sentence_count[sentence_hash] >= self.persist_thresh:
                return True
        return False
