r"""Session 22 practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s22_practice.py mywork\s22_practice.py
Work in mywork\s22_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s22_practice.py -k easy
    uv run pytest tests/test_s22_practice.py -k medium
    uv run pytest tests/test_s22_practice.py -k hard
    uv run pytest tests/test_s22_practice.py            all: 6 passed

No LLM, no server and no key are needed, and LiteLLM is not needed either: the three tasks are plain Python.
They are the three ideas of the class, written by you: the model string, the bill, and the fallback.
Look back at MAIN, at bill() and at answer() in mywork\lite_chat.py.
"""

SORRY = "Our assistant cannot answer right now. Please call your branch."


# ---- EASY ------------------------------------------------------------------
# A model string of LiteLLM is "provider/model". The provider is the part in front of the FIRST slash.
# Return the provider of a model string. A string without a slash has no provider: return "" (an empty string).
#   hint: "a/b/c".split("/") gives ["a", "b", "c"], and  "/" in text  is True when the text has a slash.
#   provider_of("groq/openai/gpt-oss-20b")   gives "groq"
#   provider_of("openai/gpt-oss-20b")        gives "openai"      (the trap of step 2)
#   provider_of("gpt-oss-20b")               gives ""
def provider_of(model_string):
    pass


# ---- MEDIUM ----------------------------------------------------------------
# Which model is the cheapest for one kind of question?
# prices is a dict like PRICES in class: the model string, and a pair of prices in US dollars for one million tokens:
#   {"groq/openai/gpt-oss-20b": (0.17, 0.36), "groq/openai/gpt-oss-120b": (0.33, 0.71)}
# For every model, work out the dollars for tokens_in and tokens_out, as in bill():
#   (tokens_in * price_in + tokens_out * price_out) / 1_000_000
# Return a pair: the model string of the cheapest model, and its dollars.
# An empty dict has no cheapest model: return ("none", 0).
#   cheapest(the dict above, 1000, 500)   gives ("groq/openai/gpt-oss-20b", 0.00035)
def cheapest(prices, tokens_in, tokens_out):
    pass


# ---- HARD ------------------------------------------------------------------
# A fallback by hand: what the Router did for you in class, written by you.
# models is a list of model strings, in the order in which they should be tried.
# ask_one is a function: ask_one(model) gives back the text of the answer, or it FAILS (it raises an error).
# Write ask_in_order(models, ask_one):
#   1. Go through the models in order. For each one, try ask_one(model).
#   2. The first model that answers wins: give back a pair, (the model string, the text). Do not ask the models after it.
#   3. If a model fails (except Exception), go on to the next one.
#   4. If every model fails, or the list is empty, give back ("none", SORRY). The customer always gets a sentence.
# The test hands in a pretend ask_one, so no key is needed. In your own code ask_one would call ask_once of lite_chat.py.
def ask_in_order(models, ask_one):
    pass
