"""Regression tests for issue 493."""
import tempfile
import unittest

from ovos_plugin_manager.utils.tts_cache import TextToSpeechCache


class TestTtsCacheCounter(unittest.TestCase):
    def test_counter_grows_once_per_utterance(self):
        d = tempfile.mkdtemp()
        c = TextToSpeechCache({"persist_cache": True, "persist_thresh": 4,
                               "preloaded_cache": d + "/persistent"}, {}, "wav")
        seen = []
        for _ in range(4):
            a = c.define_audio_file("h")
            p = c.define_phoneme_file("h")
            seen.append(("persistent" in str(a.path), "persistent" in str(p.path),
                         c._sentence_count["h"]))
        self.assertEqual(seen, [(False, False, 1), (False, False, 2),
                                (False, False, 3), (True, True, 4)])


if __name__ == "__main__":
    unittest.main()
