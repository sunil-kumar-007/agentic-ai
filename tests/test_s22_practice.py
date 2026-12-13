"""Session 22 practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s22_practice.py          all: 6 passed
    uv run pytest tests/test_s22_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s22_practice.py   (no LLM, no server and no key are needed)
First:  copy starters\\s22_practice.py mywork\\s22_practice.py
"""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PRICES = {"groq/openai/gpt-oss-20b": (0.17, 0.36), "groq/openai/gpt-oss-120b": (0.33, 0.71)}


@pytest.fixture(scope="module")
def mine():
    path = ROOT / "mywork" / "s22_practice.py"
    if not path.exists():
        pytest.fail("mywork/s22_practice.py not found. Copy it first: "
                    "copy starters\\s22_practice.py mywork\\s22_practice.py")
    spec = importlib.util.spec_from_file_location("s22_practice", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_easy_the_provider_is_in_front_of_the_first_slash(mine):
    assert mine.provider_of("groq/openai/gpt-oss-20b") == "groq", "the provider is the part in front of the FIRST slash"
    assert mine.provider_of("openai/gpt-oss-20b") == "openai", "this is the trap of step 2: without groq/ in front, the provider is openai"
    assert mine.provider_of("ollama_chat/llama3.2:3b") == "ollama_chat"


def test_easy_a_string_without_a_slash_has_no_provider(mine):
    assert mine.provider_of("gpt-oss-20b") == "", 'a string without a slash has no provider: give back "" (an empty string, not None)'
    assert mine.provider_of("") == ""


def test_medium_the_cheapest_model_and_its_dollars(mine):
    result = mine.cheapest(PRICES, 1000, 500)
    assert isinstance(result, tuple) and len(result) == 2, f"cheapest gives back a pair: the model string and its dollars; got {result!r}"
    model, dollars = result
    assert model == "groq/openai/gpt-oss-20b"
    assert dollars == pytest.approx(0.00035), "(1000 * 0.17 + 500 * 0.36) / 1_000_000 is 0.00035"


def test_medium_the_cheapest_depends_on_the_tokens(mine):
    prices = {"a/cheap-in": (0.10, 2.00), "b/cheap-out": (0.50, 0.50)}
    assert mine.cheapest(prices, 1000, 10)[0] == "a/cheap-in", "many tokens in, few out: the model with the low price for tokens in is cheaper"
    assert mine.cheapest(prices, 10, 1000)[0] == "b/cheap-out", "few tokens in, many out: the other model is cheaper. Work out the dollars for every model"
    assert mine.cheapest({}, 1000, 500) == ("none", 0), 'an empty dict has no cheapest model: give back ("none", 0)'


def test_hard_the_first_model_that_answers_wins(mine):
    asked = []

    def ask_one(model):
        asked.append(model)
        if model == "groq/main":
            raise RuntimeError("the main model is down")
        return f"An answer from {model}."

    assert mine.ask_in_order(["groq/main", "groq/backup", "groq/third"], ask_one) == ("groq/backup", "An answer from groq/backup."), \
        "the main model fails, the backup answers: give back (the model string, the text)"
    assert asked == ["groq/main", "groq/backup"], f"after the first answer no other model is asked; these were asked: {asked}"
    asked.clear()
    assert mine.ask_in_order(["groq/backup", "groq/third"], ask_one) == ("groq/backup", "An answer from groq/backup.")
    assert asked == ["groq/backup"]


def test_hard_when_every_model_fails_the_customer_gets_a_sentence(mine):
    asked = []

    def ask_one(model):
        asked.append(model)
        raise RuntimeError("down")

    try:
        result = mine.ask_in_order(["groq/main", "groq/backup"], ask_one)
    except Exception as problem:
        pytest.fail(f"every model failed and ask_in_order let the error through ({type(problem).__name__}). Use try and except Exception around ask_one(model)")
    assert result == ("none", mine.SORRY), f'when every model fails, give back ("none", SORRY); got {result!r}'
    assert asked == ["groq/main", "groq/backup"], "every model is tried once, in order, before giving up"
    assert mine.ask_in_order([], ask_one) == ("none", mine.SORRY), "an empty list of models gives the SORRY sentence too"
