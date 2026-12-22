import pytest

from ovos_plugin_manager.templates.solvers import CorpusSolver, QuestionSolver


class RecordingTranslator:
    def translate(self, text, target=None, source=None):
        return f"[{target}] {text}"


class RecordingSolver(QuestionSolver):
    """Answers in its own language only, as the Wolfram Alpha solver does."""

    def __init__(self, internal_lang="en", enable_tx=True, supported_langs=()):
        super().__init__(config={"supported_langs": list(supported_langs)},
                         internal_lang=internal_lang, enable_tx=enable_tx,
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
def test_corpus_solver_translates_the_question_and_the_answer_once(method):
    solver = EnglishCorpusSolver()
    answer = "".join(getattr(solver, method)("wie schnell ist das Licht", lang="de-DE"))
    assert solver.asked == [("[en] wie schnell ist das Licht", "en")]
    assert answer == "[de-DE] It is fast"


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-plugin-manager#532")
@pytest.mark.parametrize("supported, lang", [("en_US", "en-US"), ("deu", "de"), ("iw", "he")])
def test_supported_langs_spelling_does_not_cause_a_translation(supported, lang):
    solver = RecordingSolver("fr", supported_langs=[supported])
    assert solver.spoken_answer("how fast is light", lang=lang) == "It is fast"


@pytest.mark.xfail(strict=True, raises=AttributeError, reason="ovos-plugin-manager#531 review")
@pytest.mark.parametrize("lang, answer", [("en-US", "It is fast"), ("de-DE", "[de-DE] It is fast")])
def test_a_supported_lang_that_yaml_loads_as_a_bool_is_ignored(lang, answer):
    solver = RecordingSolver("fr", supported_langs=["en", False])  # YAML: [en, no]
    assert solver.spoken_answer("how fast is light", lang=lang) == answer
