import pytest

from ovos_plugin_manager.templates.solvers import ChatMessageSolver, CorpusSolver, QuestionSolver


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


class ArgumentsSolver(RecordingSolver):
    """Records all the arguments of each question."""

    def __init__(self, answer="It is fast", **kwargs):
        super().__init__(**kwargs)
        self.answer = answer

    def get_spoken_answer(self, query, lang=None, units=None):
        self.asked.append((query, lang, units))
        return self.answer


class EnglishChatSolver(ChatMessageSolver):
    def __init__(self):
        super().__init__(internal_lang="en", enable_tx=True,
                         translator=RecordingTranslator(), detector=object())
        self.asked = []

    def continue_chat(self, messages, lang=None, units=None):
        self.asked.append((messages[-1]["content"], lang))
        return "It is fast"


class BrokenTranslator:
    def translate(self, text, target=None, source=None):
        raise ConnectionError("the translation server is down")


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
    ("sr-Latn", "sr"),  # another script, and closest_lang finds a match without within_language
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


@pytest.mark.parametrize("supported, lang", [("en_US", "en-US"), ("deu", "de"), ("iw", "he")])
def test_supported_langs_spelling_does_not_cause_a_translation(supported, lang):
    solver = RecordingSolver("fr", supported_langs=[supported])
    assert solver.spoken_answer("how fast is light", lang=lang) == "It is fast"


@pytest.mark.parametrize("lang, answer", [("en-US", "It is fast"), ("de-DE", "[de-DE] It is fast")])
def test_a_supported_lang_that_yaml_loads_as_a_bool_is_ignored(lang, answer):
    solver = RecordingSolver("fr", supported_langs=["en", False])  # YAML: [en, no]
    assert solver.spoken_answer("how fast is light", lang=lang) == answer


def test_stream_passes_the_units():
    solver = ArgumentsSolver()
    list(solver.stream_utterances("wie schnell ist das Licht", lang="de-DE", units="metric"))
    assert solver.asked == [("[en] wie schnell ist das Licht", "en", "metric")]


def test_stream_does_not_detect_the_language_when_translation_is_off():
    solver = ArgumentsSolver(enable_tx=False)
    solver.detect_language = lambda text: "de"
    list(solver.stream_utterances("wie schnell ist das Licht"))
    assert solver.asked == [("wie schnell ist das Licht", None, None)]


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-plugin-manager#531")
def test_a_failed_translation_keeps_the_language_of_the_user():
    solver = ArgumentsSolver()
    solver.translator = BrokenTranslator()
    assert solver.spoken_answer("wie schnell ist das Licht", lang="de-DE") == "It is fast"
    assert solver.asked == [("wie schnell ist das Licht", "de-DE", None)]


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-plugin-manager#531")
def test_the_language_passed_to_a_chat_solver_is_the_language_of_the_messages():
    solver = EnglishChatSolver()
    question = "wie schnell ist das Licht"
    list(solver.stream_chat_utterances([{"role": "user", "content": question}], lang="de-DE"))
    assert solver.asked in ([(question, "de-DE")], [(f"[en] {question}", "en")])


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ovos-plugin-manager#533")
@pytest.mark.parametrize("answer", ["", " "])
def test_an_empty_answer_is_not_translated(answer):
    solver = ArgumentsSolver(answer)
    assert solver.spoken_answer("wie schnell ist das Licht", lang="de-DE") == answer
    assert "".join(solver.stream_utterances("wie schnell ist das Licht", lang="de-DE")).strip() == ""
