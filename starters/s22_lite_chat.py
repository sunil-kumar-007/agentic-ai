# Starter for Session 22. Copy it into mywork (from the adv-genai folder):  copy starters\s22_lite_chat.py mywork\lite_chat.py
# Your places are marked  # ---- YOUR CODE: step N.  Everything else is given: read it, do not retype it.
r"""Session 22: one way of calling many models, with LiteLLM.
The model becomes a setting: a string. A Router asks the next model when the first one fails, and every answer gets a bill.
Which models, in which order, and what the customer reads when all of them fail are still our decisions.

Run one step at a time, from the adv-genai folder:    uv run python mywork\lite_chat.py 1      (then 2, 3, 4, 5)
No server is needed today.
"""

import logging
import os
import sys
import time

os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")  # LiteLLM uses the price list inside the package and fetches nothing at start

import litellm
from dotenv import load_dotenv
from litellm import Router, completion

load_dotenv(override=True)
litellm.suppress_debug_info = True  # no advertising lines under an error
logging.getLogger("LiteLLM Router").setLevel(logging.CRITICAL)  # step 3 lets a model fail on purpose: no long report for that
logging.getLogger("LiteLLM").setLevel(logging.CRITICAL)

SYSTEM = "You are the assistant of Setu Bank. Answer in one or two short sentences."
QUESTION = "What is a fixed deposit?"
BACKUP = "groq/" + os.getenv("BACKUP_MODEL", "openai/gpt-oss-120b")  # the second model: bigger, slower, dearer
NO_SUCH = "groq/openai/no-such-model"  # a model that does not exist: we use it to see a failure
SORRY = "Our assistant cannot answer right now. Please call your branch."  # what the customer reads when every model fails

# US dollars for one million tokens: (tokens in, tokens out). Read from Groq's model page. Prices change: check the page.
PRICES = {
    "groq/openai/gpt-oss-20b": (0.17, 0.36),
    "groq/openai/gpt-oss-120b": (0.33, 0.71),
}
RUPEES_PER_DOLLAR = 84.5  # the USD rate of our branch API (Session 20b): a classroom number, not today's rate
PER_DAY = 10000  # questions a day, for the bill of a month
LOG = []  # one line for every question: step 5


def messages_for(question):
    """The two messages of every call today: the list of dicts of Session 19."""
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]


# ======================================================================== step 1: one call, and the model is a string
# ---- YOUR CODE: step 1, first place: one line in place of the next line ----
# The model string of LiteLLM is "provider/model". Our provider is Groq: join "groq/" and the model name from .env, os.getenv("MODEL")
MAIN = None


def ask_once(model, question):
    """One call to one model, with LiteLLM. Gives back the whole reply."""
    # ---- YOUR CODE: step 1, second place: one line in place of the next line ----
    # Give back completion(...) with four things, each with its name: model=model, messages=messages_for(question),
    # api_key from .env (os.getenv("API_KEY")) and temperature=0
    return None


def sent_to(response):
    """The address LiteLLM sent the request to. We never wrote it: LiteLLM knows it from the word groq."""
    return response._hidden_params.get("api_base")


# ======================================================================== step 2: the same code, a second model
def compare(question):
    """Ask MAIN and BACKUP the same question. Gives back a list of pairs: (model, text of the answer)."""
    answers = []
    # ---- YOUR CODE: step 2: three lines in place of the next line ----
    # 1. A for loop over the two model strings:  for model in [MAIN, BACKUP]:
    # 2. Inside the loop, ask that model:  reply = ask_once(model, question)
    # 3. Inside the loop, add a pair to answers: the model, and the text of the reply (reply.choices[0].message.content)
    pass
    return answers


# ======================================================================== step 3: a Router, and a fallback
def entry(name, model):
    """One line of the Router's list: a name of OUR OWN in front, the real model string and the key behind it."""
    return {"model_name": name, "litellm_params": {"model": model, "api_key": os.getenv("API_KEY")}}


def make_router(main, backup):
    """A Router with two names of our own: setu-chat (the main model) and setu-backup (the second model)."""
    # ---- YOUR CODE: step 3, first half: put two entries into the list (between the square brackets of model_list) ----
    # entry("setu-chat", main), entry("setu-backup", backup)
    # ---- YOUR CODE: step 3, second half: one more line inside Router(...), under model_list ----
    # fallbacks=[{"setu-chat": ["setu-backup"]}],          when setu-chat fails, ask setu-backup
    return Router(
        model_list=[],
        num_retries=1,  # a model that is busy is asked once more before we give up on it
        timeout=30,  # seconds: a model that hangs counts as a failure
    )


def ask(router, question):
    """One call through the Router. We ask for OUR name, setu-chat; the Router decides which model answers."""
    return router.completion(model="setu-chat", messages=messages_for(question), temperature=0)


def answered_by(response):
    """The model string of the model that really answered. After a fallback it is not the one we asked for."""
    return response._hidden_params.get("litellm_model_name") or response.model


def fallbacks_used(response):
    """How many times the Router went to the next name before this answer came. 0: the main model answered."""
    headers = response._hidden_params.get("additional_headers") or {}
    return int(headers.get("x-litellm-attempted-fallbacks") or 0)


# ======================================================================== step 4: the bill
def bill(response):
    """What one answer cost: tokens in, tokens out, dollars and rupees, at the prices of the model that answered."""
    model = answered_by(response)
    if model not in PRICES:
        raise KeyError(f"no price for {model} in PRICES: add a line for it")
    # ---- YOUR CODE: step 4: four lines in place of the next four lines ----
    # 1. Take the two prices of this model out of PRICES:  price_in, price_out = PRICES[model]
    # 2. tokens_in is response.usage.prompt_tokens (what we sent)
    # 3. tokens_out is response.usage.completion_tokens (what the model wrote)
    # 4. dollars: tokens_in times price_in, plus tokens_out times price_out, and the sum divided by 1_000_000
    #    (the prices are for one million tokens)
    tokens_in = 0
    tokens_out = 0
    dollars = 0
    return None
    return {"model": model, "tokens_in": tokens_in, "tokens_out": tokens_out, "dollars": dollars, "rupees": dollars * RUPEES_PER_DOLLAR}


def library_dollars(response):
    """LiteLLM's own figure for the same answer, from the price list inside the package."""
    return response._hidden_params.get("response_cost")


def month(one_bill):
    """The bill of a month in rupees, if PER_DAY questions a day cost what this one cost."""
    return round(one_bill["rupees"] * PER_DAY * 30)


# ======================================================================== step 5: every question ends with a sentence and a line in the log
def log_line(response, started):
    """One line for the log when a model answered."""
    line = bill(response) or {"model": answered_by(response)}
    line["fallbacks"] = fallbacks_used(response)
    line["seconds"] = round(time.perf_counter() - started, 2)
    return line


def failure_line(problem, started):
    """One line for the log when no model answered: the name of the error, and how long the customer waited."""
    return {"model": "none", "error": type(problem).__name__, "seconds": round(time.perf_counter() - started, 2)}


def answer(router, question):
    """One question of a customer. Gives back a sentence in every case, and writes one line into LOG."""
    started = time.perf_counter()
    # ---- YOUR CODE: step 5: six lines in place of the next line ----
    # 1. try:
    # 2.     response = ask(router, question)
    # 3. except Exception as problem:                               whatever went wrong, the customer gets a sentence
    # 4.     add failure_line(problem, started) to LOG
    # 5.     give back SORRY
    # Then, after the try and except, not inside them:
    # 6. add log_line(response, started) to LOG, and give back the text of the answer: response.choices[0].message.content
    return "answer is not written yet"


# ======================================================================== try it (given; nothing to write below this line)
def not_yet(step, what):
    sys.exit(f"Step {step} is not written yet: {what}. Look for the marker YOUR CODE: step {step}.")


def who(response):
    return f"answered by {answered_by(response)} after {fallbacks_used(response)} fallback(s)"


def show_bill(one_bill):
    print(f"  {one_bill['model']}: {one_bill['tokens_in']} tokens in, {one_bill['tokens_out']} tokens out")
    print(f"  one answer: ${one_bill['dollars']:.6f} = {one_bill['rupees']:.4f} rupees")
    print(f"  {PER_DAY:,} such answers a day, for 30 days: {month(one_bill):,} rupees")


def show_line(line):
    if "error" in line:
        print(f"  {line['model']:<25} error {line['error']}  seconds {line['seconds']}")
    else:
        print(f"  {line['model']:<25} fallbacks {line['fallbacks']}  tokens {line['tokens_in']} in, {line['tokens_out']} out  rupees {line['rupees']:.4f}  seconds {line['seconds']}")


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "1"
    if MAIN is None:
        not_yet(1, "MAIN is still None")
    if step == "1":
        reply = ask_once(MAIN, QUESTION)
        if reply is None:
            not_yet(1, "ask_once still gives back None")
        print("model string:", MAIN)
        print(type(reply).__name__)
        print(reply.choices[0].message.content)
        print("tokens in:", reply.usage.prompt_tokens, "| tokens out:", reply.usage.completion_tokens, "| total:", reply.usage.total_tokens)
        print("sent to:", sent_to(reply))
    if step == "2":
        print("The first word of a model string is the provider:")
        for text in [MAIN, os.getenv("MODEL")]:
            try:
                model, provider, _, _ = litellm.get_llm_provider(text)
                print(f"  {text:<26} provider: {provider:<8} model: {model}")
            except Exception:
                print(f"  {text:<26} LiteLLM does not know a provider for this string")
        pairs = compare(QUESTION)
        if not pairs:
            not_yet(2, "compare gives back an empty list")
        for model, text in pairs:
            print(model)
            print("  ", text)
    if step == "3":
        router = make_router(MAIN, BACKUP)
        if not router.model_list:
            not_yet(3, "the list model_list of the Router is still empty")
        print("1. Both models are well. We ask for setu-chat.")
        reply = ask(router, QUESTION)
        print("  ", who(reply))
        print("  ", reply.choices[0].message.content)
        print(f"2. The main model is {NO_SUCH}: it does not exist. We ask for setu-chat again.")
        try:
            reply = ask(make_router(NO_SUCH, BACKUP), QUESTION)
            print("  ", who(reply))
            print("  ", reply.choices[0].message.content)
        except Exception as problem:
            print(f"   {type(problem).__name__}: the main model failed, and nobody else was asked.")
            print("   The customer gets an error. (Second half of step 3: the line fallbacks=...)")
    if step == "4":
        for model in [MAIN, BACKUP]:
            reply = ask_once(model, QUESTION)
            one_bill = bill(reply)
            if one_bill is None:
                not_yet(4, "bill still gives back None")
            show_bill(one_bill)
            print(f"  LiteLLM's own figure, from the price list inside the package: ${library_dollars(reply):.6f}")
    if step == "5":
        routers = [("both models well", make_router(MAIN, BACKUP)), ("the main model fails", make_router(NO_SUCH, BACKUP)), ("both models fail", make_router(NO_SUCH + "-2", NO_SUCH + "-3"))]
        for what, router in routers:
            text = answer(router, QUESTION)
            if text == "answer is not written yet":
                not_yet(5, "answer still gives back its first line")
            print(f"{what}: the customer reads: {text}")
        print("LOG:")
        for line in LOG:
            show_line(line)
