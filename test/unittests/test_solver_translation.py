import pytest

from ovos_plugin_manager.templates.solvers import CorpusSolver, QuestionSolver


class RecordingTranslator:
    def translate(self, text, target=None, source=None):
        return f"[{target}] {text}"


class RecordingSolver(QuestionSolver):
    """Answers in its own language only, as the Wolfram Alpha solver does."""

    def __init__(self, internal_lang="en", enable_tx=True):
        super().__init__(internal_lang=internal_lang, enable_tx=enable_tx,
                         translator=RecordingTranslator(), detector=object())
        self.asked = []

    def get_spoken_answer(self, query, lang=None, units=None):
        self.asked.append(query)
        return "It is fast"


class EnglishCorpusSolver(CorpusSolver):
    def __init__(self):
        super().__init__(internal_lang="en", enable_tx=True,
                         translator=RecordingTranslator(), detector=object())
        self.asked = []

    def load_corpus(self, corpus):
        pass

    def query(self, query, lang, k=3):
        self.asked.append((query, lang))
        return [("It is fast", 1.0)]


@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="ovos-plugin-manager#527")
def test_stream_translates_the_question_and_the_answer():
    solver = RecordingSolver()
    answer = list(solver.stream_utterances("wie schnell ist das Licht", lang="de-DE"))
    assert solver.asked == ["[en] wie schnell ist das Licht"]
    assert answer == ["[de-DE] It is fast"]


@pytest.mark.parametrize("lang, internal_lang", [
    ("en-US", "en"),
    ("en-GB", "en-US"),
    ("pt-BR", "pt-PT"),
])
def test_stream_does_not_translate_a_regional_variant_of_the_solver_language(lang, internal_lang):
    solver = RecordingSolver(internal_lang)
    answer = list(solver.stream_utterances("how fast is light", lang=lang))
    assert solver.asked == ["how fast is light"]
    assert answer == ["It is fast"]


def test_stream_does_not_translate_when_translation_is_off():
    solver = RecordingSolver(enable_tx=False)
    answer = list(solver.stream_utterances("wie schnell ist das Licht", lang="de-DE"))
    assert solver.asked == ["wie schnell ist das Licht"]
    assert answer == ["It is fast"]


@pytest.mark.parametrize("lang, internal_lang", [
    ("lb", "de"),  # a German match for Luxembourgish is another language
    ("zh-TW", "zh-CN"),  # another script
])
def test_spoken_answer_translates_another_language_or_script(lang, internal_lang):
    solver = RecordingSolver(internal_lang)
    assert solver.spoken_answer("question", lang=lang) == f"[{lang}] It is fast"
    assert solver.asked == [f"[{internal_lang}] question"]


@pytest.mark.parametrize("method", ["spoken_answer", "stream_utterances"])
@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="ovos-plugin-manager#529")
def test_corpus_solver_translates_the_question_and_the_answer_once(method):
    solver = EnglishCorpusSolver()
    answer = "".join(getattr(solver, method)("wie schnell ist das Licht", lang="de-DE"))
    assert solver.asked == [("[en] wie schnell ist das Licht", "en")]
    assert answer == "[de-DE] It is fast"
