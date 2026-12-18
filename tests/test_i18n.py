"""All three languages have the same texts (keys, list lengths, options)."""

import re

import pytest

from core.questions import QUESTIONS
from i18n import DECIMAL_SEP, DEFAULT_LANG, HTML_LANG, LANGUAGES, TEXTS


def shape(value):
    """Structure of a text tree without the words: keys, list lengths, placeholders."""
    if isinstance(value, dict):
        return {key: shape(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [shape(item) for item in value]
    return sorted(set(re.findall(r"\{(\w+)\}", value)))


def test_language_lists_agree():
    assert set(LANGUAGES) == set(TEXTS) == set(HTML_LANG) == set(DECIMAL_SEP)
    assert DEFAULT_LANG in LANGUAGES


@pytest.mark.parametrize("lang", [lang for lang in LANGUAGES if lang != "ru"])
def test_same_keys_and_placeholders_as_russian(lang):
    assert shape(TEXTS[lang]) == shape(TEXTS["ru"])


@pytest.mark.parametrize("lang", LANGUAGES)
def test_every_option_has_a_label(lang):
    for question, info in QUESTIONS.items():
        texts = TEXTS[lang]["questions"][question]
        assert texts["label"]
        if info["type"] == "chips":
            assert set(texts["options"]) == set(info["options"])
            assert all(texts["options"].values())
        if info["type"] == "scale":
            assert texts["low"] and texts["high"]


@pytest.mark.parametrize("lang", LANGUAGES)
def test_no_angle_brackets_except_bold(lang):
    """Texts go into st.html: only the b tag is used on purpose."""
    def walk(value):
        if isinstance(value, dict):
            for item in value.values():
                yield from walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                yield from walk(item)
        else:
            yield value
    for text in walk(TEXTS[lang]):
        assert re.sub(r"</?b>", "", text).count("<") == 0, text
