r"""Session 22 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s22.py -k step3     only what you built in step 3
    uv run pytest tests/test_s22.py              everything: 13 passed

The tests read YOUR file in mywork: lite_chat.py (it starts as a copy of starters\s22_lite_chat.py; you fill in
the places marked YOUR CODE).
They start a pretend provider on a free port of your own laptop and point LiteLLM at it. So they cost nothing,
need no internet and no key, and your .env is not read.
They check what your CODE sends and does: the model strings, the calls that leave your laptop, who answers when
a model fails, the bill and the log. What the real models answer, and what they really cost you,
only your own runs of lite_chat.py can tell you.
Two of the tests take about two seconds each: LiteLLM waits a moment before it asks a failing model again.
"""
import importlib
import os
import socket
import sys
import threading
import time
from pathlib import Path

import dotenv
import pytest
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))

SMALL, BIG = "openai/gpt-oss-20b", "openai/gpt-oss-120b"
QUESTION = "What is a fixed deposit?"
pytestmark = pytest.mark.filterwarnings("ignore")  # LiteLLM's own internal warnings are not about your code


def behind(step):
    return f"Catch up: Copy-Item -Recurse -Force catchup\\s22\\step{step}\\* mywork\\"


# ---- a pretend provider: it speaks the HTTP of Groq and keeps every request ----
# A model whose name contains "gone" answers 404, "down" answers 503. Every other model answers.
pretend_provider = FastAPI()
calls = []     # the model name of every request that arrived, in order
bodies = []    # every request body that arrived
headers = []   # the Authorization header of every request


@pretend_provider.post("/v1/chat/completions")
async def completions(request: Request):
    body = await request.json()
    model = body["model"]
    calls.append(model)
    bodies.append(body)
    headers.append(request.headers.get("authorization"))
    if "gone" in model:
        return JSONResponse(status_code=404, content={"error": {"message": f"The model `{model}` does not exist.", "type": "test"}})
    if "down" in model:
        return JSONResponse(status_code=503, content={"error": {"message": "The service is not available.", "type": "test"}})
    choice = {"index": 0, "message": {"role": "assistant", "content": f"An answer from {model}."}, "finish_reason": "stop"}
    return {"id": "pretend", "object": "chat.completion", "created": 0, "model": model, "choices": [choice],
            "usage": {"prompt_tokens": 100, "completion_tokens": 50, "total_tokens": 150}, "service_tier": "on_demand"}


@pytest.fixture(scope="session")
def provider():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(pretend_provider, host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(200):
        if server.started:
            break
        time.sleep(0.05)
    yield f"http://127.0.0.1:{port}/v1"
    server.should_exit = True


@pytest.fixture(scope="session")
def lite(provider):
    """YOUR mywork/lite_chat.py, with LiteLLM pointed at the pretend provider. Your .env is not read."""
    if not (MYWORK / "lite_chat.py").exists():
        pytest.fail("mywork/lite_chat.py not found. Copy the starter: copy starters\\s22_lite_chat.py mywork\\lite_chat.py")
    try:
        importlib.import_module("litellm")
    except ImportError:
        pytest.fail("The package litellm is not installed. In the adv-genai folder: git pull, then uv sync")
    names = ("GROQ_API_BASE", "GROQ_API_KEY", "API_KEY", "MODEL", "BACKUP_MODEL", "BASE_URL")
    old_values = {name: os.environ.get(name) for name in names}
    old_load = dotenv.load_dotenv
    os.environ.update({"GROQ_API_BASE": provider, "API_KEY": "not-a-real-key", "MODEL": SMALL})
    os.environ.pop("BACKUP_MODEL", None)
    os.environ.pop("GROQ_API_KEY", None)
    dotenv.load_dotenv = lambda *args, **kwargs: False
    try:
        sys.modules.pop("lite_chat", None)
        module = importlib.import_module("lite_chat")
    finally:
        dotenv.load_dotenv = old_load
    yield module
    for name, value in old_values.items():
        if value is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = value


@pytest.fixture
def seen(lite):
    """A fresh notebook of the pretend provider, and an empty LOG in your file."""
    calls.clear()
    bodies.clear()
    headers.clear()
    lite.LOG.clear()
    return calls


def main_of(lite, step):
    if getattr(lite, "MAIN", None) is None:
        pytest.fail("MAIN is still None in your lite_chat.py. It belongs to step 1. " + behind(step))
    return lite.MAIN


def router_of(lite, main, backup):
    main_of(lite, 3)
    router = lite.make_router(main, backup)
    if not router.model_list:
        pytest.fail("the Router of make_router has an empty model_list. Put the two entries into it: "
                    'entry("setu-chat", main), entry("setu-backup", backup). ' + behind(3))
    return router


def text_of(reply):
    return reply.choices[0].message.content


# ---- step 1: one call, and the model is a string ----

def test_step1_the_model_string_names_the_provider_first(lite):
    main = main_of(lite, 1)
    assert main == "groq/" + SMALL, \
        f'MAIN should be "groq/" joined with the model name from .env: "groq/" + os.getenv("MODEL"). With MODEL={SMALL} that is groq/{SMALL}; yours is {main!r}'


def test_step1_ask_once_makes_one_call_with_two_messages(lite, seen):
    reply = lite.ask_once(main_of(lite, 1), QUESTION)
    if reply is None:
        pytest.fail("ask_once still gives back None. Write the line with completion(...) in its place. " + behind(1))
    assert seen == [SMALL], \
        f"ask_once makes one call, and the provider receives the model name without the word groq/ in front; the provider received {seen}"
    body = bodies[0]
    assert [message["role"] for message in body["messages"]] == ["system", "user"], "send the two messages of messages_for(question)"
    assert body["messages"][0]["content"] == lite.SYSTEM and body["messages"][1]["content"] == QUESTION
    assert body.get("temperature") == 0, f"give completion temperature=0, as in every session so far; the request had {body.get('temperature')!r}"
    assert headers[0] == "Bearer not-a-real-key", \
        'the key must travel with the call: api_key=os.getenv("API_KEY"). The provider received no key, or another one'
    assert text_of(reply) == f"An answer from {SMALL}.", "ask_once gives back the whole reply of completion(...), not only its text"
    assert reply.usage.prompt_tokens == 100


# ---- step 2: the same code, a second model ----

def test_step2_compare_asks_both_models_in_order(lite, seen):
    main_of(lite, 2)
    pairs = lite.compare(QUESTION)
    if not pairs:
        pytest.fail("compare gives back an empty list. Write the for loop with its two lines. " + behind(2))
    assert seen == [SMALL, BIG], f"compare asks MAIN first and BACKUP second, one call each; the provider received {seen}"
    assert bodies[0]["messages"] == bodies[1]["messages"], "both models get the same messages: only the model string changes"


def test_step2_compare_gives_back_pairs_of_model_and_text(lite, seen):
    main_of(lite, 2)
    pairs = lite.compare(QUESTION)
    assert pairs == [(lite.MAIN, f"An answer from {SMALL}."), (lite.BACKUP, f"An answer from {BIG}.")], \
        f"compare gives back a list of two pairs, each one (the model string, the text of the answer); yours gave {pairs!r}. " + behind(2)


# ---- step 3: a Router, and a fallback ----

def test_step3_the_router_knows_two_names_of_our_own(lite):
    router = router_of(lite, lite.MAIN, lite.BACKUP)
    names = [one["model_name"] for one in router.model_list]
    assert names == ["setu-chat", "setu-backup"], \
        f'the Router needs two entries, in this order: entry("setu-chat", main), entry("setu-backup", backup); yours has the names {names}. ' + behind(3)
    models = [one["litellm_params"]["model"] for one in router.model_list]
    assert models == [lite.MAIN, lite.BACKUP], f"behind setu-chat stands main, behind setu-backup stands backup; yours has {models}"


def test_step3_a_main_model_that_is_well_answers_alone(lite, seen):
    router = router_of(lite, lite.MAIN, lite.BACKUP)
    reply = lite.ask(router, QUESTION)
    assert seen == [SMALL], f"when the main model answers, the backup is not asked; the provider received {seen}"
    assert bodies[0]["model"] == SMALL, "we ask the Router for setu-chat; the provider must receive the real model name, not our name"
    assert lite.answered_by(reply) == lite.MAIN and lite.fallbacks_used(reply) == 0


def test_step3_when_the_main_model_is_gone_the_backup_answers(lite, seen):
    router = router_of(lite, "groq/gone-in-step3", lite.BACKUP)
    try:
        reply = lite.ask(router, QUESTION)
    except Exception as problem:
        pytest.fail(f"the main model failed and the customer got an error ({type(problem).__name__}): nobody else was asked. "
                    'Write the line  fallbacks=[{"setu-chat": ["setu-backup"]}],  into Router(...). The two names must be spelled as in model_list. ' + behind(3))
    assert seen == ["gone-in-step3", BIG], f"one call to the main model, then one to the backup; the provider received {seen}"
    assert text_of(reply) == f"An answer from {BIG}."
    assert lite.answered_by(reply) == lite.BACKUP and lite.fallbacks_used(reply) == 1


def test_step3_a_model_that_is_down_is_asked_once_more_before_the_backup(lite, seen):
    router = router_of(lite, "groq/down-in-step3", lite.BACKUP)
    try:
        reply = lite.ask(router, QUESTION)
    except Exception as problem:
        pytest.fail(f"the main model was down and the customer got an error ({type(problem).__name__}). "
                    'Write the line  fallbacks=[{"setu-chat": ["setu-backup"]}],  into Router(...). ' + behind(3))
    assert seen == ["down-in-step3", "down-in-step3", BIG], \
        f"with num_retries=1 a model that is down is asked twice, and then the backup is asked; the provider received {seen}. Leave num_retries=1 as it is"
    assert lite.answered_by(reply) == lite.BACKUP


# ---- step 4: the bill ----

def bill_of(lite, reply):
    one_bill = lite.bill(reply)
    if one_bill is None:
        pytest.fail("bill still gives back None. Write the four lines of step 4 in place of the four lines of the starter. " + behind(4))
    return one_bill


def test_step4_the_bill_of_one_answer(lite, seen):
    reply = lite.ask_once(main_of(lite, 4), QUESTION)
    one_bill = bill_of(lite, reply)
    assert one_bill["model"] == lite.MAIN
    assert (one_bill["tokens_in"], one_bill["tokens_out"]) == (100, 50), \
        f"tokens_in is response.usage.prompt_tokens and tokens_out is response.usage.completion_tokens; the reply had 100 and 50, your bill has {one_bill['tokens_in']} and {one_bill['tokens_out']}"
    price_in, price_out = lite.PRICES[lite.MAIN]
    right = (100 * price_in + 50 * price_out) / 1_000_000
    assert one_bill["dollars"] == pytest.approx(right), \
        f"dollars = (tokens_in * price_in + tokens_out * price_out) / 1_000_000. For 100 tokens in and 50 out that is {right:.8f}; your bill says {one_bill['dollars']!r}"
    assert one_bill["rupees"] == pytest.approx(right * lite.RUPEES_PER_DOLLAR)


def test_step4_the_bill_uses_the_prices_of_the_model_that_answered(lite, seen):
    router = router_of(lite, "groq/gone-in-step4", lite.BACKUP)
    reply = lite.ask(router, QUESTION)
    one_bill = bill_of(lite, reply)
    price_in, price_out = lite.PRICES[lite.BACKUP]
    right = (100 * price_in + 50 * price_out) / 1_000_000
    assert one_bill["model"] == lite.BACKUP, "after a fallback the bill is for the model that really answered"
    assert one_bill["dollars"] == pytest.approx(right), \
        f"the backup answered, so its prices count: PRICES[model], with the model that is given at the top of bill. Expected {right:.8f} dollars, got {one_bill['dollars']!r}"


# ---- step 5: every question ends with a sentence and a line in the log ----

def answer_of(lite, router):
    text = lite.answer(router, QUESTION)
    if text == "answer is not written yet":
        pytest.fail("the six lines of step 5 are not written yet in answer. " + behind(5))
    return text


def test_step5_an_answer_and_one_line_in_the_log(lite, seen):
    text = answer_of(lite, router_of(lite, lite.MAIN, lite.BACKUP))
    assert text == f"An answer from {SMALL}.", f"answer gives back the text of the reply: response.choices[0].message.content; got {text!r}"
    assert len(lite.LOG) == 1, f"every question writes one line into LOG; LOG has {len(lite.LOG)} lines. LOG.append(log_line(response, started))"
    line = lite.LOG[0]
    assert line["model"] == lite.MAIN and line["fallbacks"] == 0 and "seconds" in line


def test_step5_a_fallback_is_in_the_log(lite, seen):
    text = answer_of(lite, router_of(lite, "groq/gone-in-step5", lite.BACKUP))
    assert text == f"An answer from {BIG}."
    assert len(lite.LOG) == 1 and lite.LOG[0]["model"] == lite.BACKUP and lite.LOG[0]["fallbacks"] == 1, \
        f"the log line must name the model that really answered, and count the fallback; LOG is {lite.LOG}"


def test_step5_when_every_model_fails_the_customer_reads_the_sorry_sentence(lite, seen):
    router = router_of(lite, "groq/gone-main-in-step5", "groq/gone-backup-in-step5")
    try:
        text = lite.answer(router, QUESTION)
    except Exception as problem:
        pytest.fail(f"both models failed and answer let the error through ({type(problem).__name__}): the customer would see a crash. "
                    "Put the call ask(router, question) inside try, and give back SORRY in except. " + behind(5))
    if text == "answer is not written yet":
        pytest.fail("the six lines of step 5 are not written yet in answer. " + behind(5))
    assert text == lite.SORRY, f"when no model answers, the customer reads SORRY; got {text!r}"
    assert seen == ["gone-main-in-step5", "gone-backup-in-step5"], f"both models were tried before giving up; the provider received {seen}"
    assert len(lite.LOG) == 1 and lite.LOG[0]["model"] == "none" and "error" in lite.LOG[0], \
        f"a failure is written into the log too: LOG.append(failure_line(problem, started)); LOG is {lite.LOG}"
