r"""Session 20b checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s20b.py -k step3     only what you built in step 3
    uv run pytest tests/test_s20b.py              everything: 15 passed

The tests read YOUR files in mywork: chat_api.py and bank_tools.py (they start as copies of
starters\s20b_chat_api.py and starters\s20b_bank_tools.py; you fill in the places marked YOUR CODE).
They use a pretend LLM and a pretend branch service on a free port, so they cost nothing,
need no internet and no key, and your own servers do not have to be running.
They check what your CODE does when a model asks for tools again and again: what it runs, when it stops and what it records.
Whether the real model asks for the right tools in the right order, only your own questions in /docs can tell you.
"""
import importlib
import json
import os
import socket
import sys
import threading
import time
import warnings
from pathlib import Path
from types import SimpleNamespace

import pytest
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))
os.environ.setdefault("API_KEY", "not-a-real-key")

DOLLARS = "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?"
KAVYA = {"customer": "Kavya Reddy", "product": "home loan", "outstanding": 2940000, "emi": 27800, "emi_day": 5}


def behind(step):
    return f"Catch up: Copy-Item -Recurse -Force catchup\\s20b\\step{step}\\* mywork\\"


# ---- a pretend branch service: the two endpoints of your branch_api.py that today's tools call ----
pretend_branch = FastAPI()
RATES = {"USD": 84.5, "EUR": 91.2, "GBP": 107.3}
applications = []


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


@pretend_branch.get("/rates/{currency}")
def get_rate(currency: str):
    if currency not in RATES:
        raise HTTPException(status_code=404, detail=f"no rate for {currency}")
    return {"currency": currency, "rate": RATES[currency]}


@pretend_branch.post("/applications", status_code=201)
def create_application(application: Application):
    applications.append(application)
    return {"id": f"BR-{len(applications)}", "name": application.name, "amount": application.amount}


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


@pytest.fixture(scope="session")
def branch_url():
    port = free_port()
    server = uvicorn.Server(uvicorn.Config(pretend_branch, host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(100):
        if server.started:
            break
        time.sleep(0.05)
    yield f"http://127.0.0.1:{port}"
    server.should_exit = True


@pytest.fixture(scope="module")
def tools():
    if not (MYWORK / "bank_tools.py").exists():
        pytest.fail("mywork/bank_tools.py not found. Copy the starter: copy starters\\s20b_bank_tools.py mywork\\bank_tools.py")
    return importlib.import_module("bank_tools")


@pytest.fixture(scope="module")
def api():
    if not (MYWORK / "chat_api.py").exists():
        pytest.fail("mywork/chat_api.py not found. Copy the starter: copy starters\\s20b_chat_api.py mywork\\chat_api.py")
    return importlib.import_module("chat_api")


@pytest.fixture
def branch(tools, branch_url, monkeypatch):
    """Point the student's tools at the pretend branch service, and start with no applications."""
    if not hasattr(tools, "BRANCH"):
        pytest.fail("there is no BRANCH in your bank_tools.py: it is not today's file. " + behind(1))
    monkeypatch.setattr(tools, "BRANCH", branch_url)
    applications.clear()
    return applications


def need(module, name, step):
    if not hasattr(module, name):
        pytest.fail(f"there is no {name} in your {module.__name__}.py. It belongs to step {step}. " + behind(step))
    return getattr(module, name)


def wants(name, arguments, call_id="call_1"):
    """What a model sends back when it asks for a tool: no text, and one tool call."""
    if not isinstance(arguments, str):
        arguments = json.dumps(arguments)
    call = SimpleNamespace(id=call_id, type="function", function=SimpleNamespace(name=name, arguments=arguments))
    return SimpleNamespace(content=None, tool_calls=[call])


class Pretend:
    """A pretend LLM. It answers with the items of `script`, in order, and keeps everything it was sent.
    An item is a string (a normal answer) or the result of wants(...) (a request for a tool).
    When the script is used up it keeps asking for get_loan: a model that never stops."""

    def __init__(self, monkeypatch, api, script):
        self.script = list(script)
        self.calls = []
        monkeypatch.setattr(api, "client", SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=self.create))))
        monkeypatch.setattr(api, "MEMORY", "full", raising=False)
        for name in ("sessions", "summaries"):
            if hasattr(api, name):
                getattr(api, name).clear()
        self.http = TestClient(api.app, raise_server_exceptions=False)

    async def create(self, **kwargs):
        kwargs["messages"] = [dict(m) for m in kwargs["messages"]]
        self.calls.append(kwargs)
        if len(self.calls) > 12:
            raise RuntimeError("more than 12 calls to the model for one question: the loop has no limit (step 3)")
        if kwargs.get("tool_choice") == "none":
            item = "I could not finish that. Please ask at the branch."
            if self.script and isinstance(self.script[0], str):
                item = self.script.pop(0)
        elif self.script:
            item = self.script.pop(0)
        else:
            item = wants("get_loan", {"customer_id": "C1001"}, call_id=f"call_{len(self.calls)}")
        if isinstance(item, str):
            item = SimpleNamespace(content=item, tool_calls=None)
        return SimpleNamespace(choices=[SimpleNamespace(message=item)], usage=SimpleNamespace(prompt_tokens=100))

    def say(self, message, expect=200):
        response = self.http.post("/chat", json={"session_id": "s1", "message": message})
        assert response.status_code == expect, f"POST /chat answered {response.status_code}, expected {expect}: {response.text}"
        return response.json()


def tool_messages(call):
    return [json.loads(m["content"]) for m in call["messages"] if m["role"] == "tool"]


# ---- step 1: a tool that calls your own service ----

def test_step1_to_rupees_asks_the_branch_service(tools, branch):
    to_rupees = need(tools, "to_rupees", 1)
    assert to_rupees(20000, "USD") == {"currency": "USD", "rate": 84.5, "rupees": 1690000}, \
        f'to_rupees(20000, "USD") should return currency, rate and rupees (rounded), from the answer of the branch; got {to_rupees(20000, "USD")}. ' + behind(1)
    assert to_rupees(500, "GBP")["rupees"] == 53650, "500 pounds at 107.3 is 53,650 rupees"


def test_step1_a_refusal_or_a_silent_branch_is_an_answer_and_not_a_crash(tools, branch, monkeypatch):
    to_rupees = need(tools, "to_rupees", 1)
    assert to_rupees(100, "XYZ") == {"error": "no rate for XYZ"}, \
        f'when the branch answers 404, return its "detail" as an error dict; got {to_rupees(100, "XYZ")}'
    monkeypatch.setattr(tools, "BRANCH", f"http://127.0.0.1:{free_port()}")
    assert to_rupees(100, "USD") == {"error": "the branch service is not answering"}, \
        "when nothing listens at BRANCH (httpx.ConnectError), return an error dict the model can read"


def test_step1_the_new_tool_is_described_and_available(api):
    names = [tool["function"]["name"] for tool in need(api, "TOOLS", 1)]
    assert names[:3] == ["get_loan", "emi", "to_rupees"], f"TOOLS should describe get_loan, emi and to_rupees, in that order; it has {names}"
    described = api.TOOLS[2]["function"]
    assert len(described.get("description", "")) > 20, "give to_rupees a description: the model chooses a tool by reading it"
    assert described["parameters"]["required"] == ["amount", "currency"], 'to_rupees needs two required parameters: amount, currency'
    assert "to_rupees" in need(api, "AVAILABLE", 1), "add to_rupees to AVAILABLE, or run_tool will answer: no tool to_rupees"


# ---- step 2: the loop ----

def test_step2_two_tools_in_a_row_and_then_the_answer(api, branch, monkeypatch):
    need(api, "tool_loop", 2)
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 20000, "currency": "USD"}, "call_1"),
                                     wants("emi", {"amount": 1690000, "annual_rate": 9, "years": 5}, "call_2"),
                                     "The EMI would be 35,082 rupees a month."])
    answer = llm.say(DOLLARS)
    assert len(llm.calls) == 3, f"the model asked twice and then answered: that is three calls; there were {len(llm.calls)}. In step 2 choice lets the model ask again. " + behind(2)
    assert [m["role"] for m in llm.calls[2]["messages"]] == ["system", "user", "assistant", "tool", "assistant", "tool"], \
        f"the third call should carry both rounds; it sent {[m['role'] for m in llm.calls[2]['messages']]}"
    assert tool_messages(llm.calls[2]) == [{"currency": "USD", "rate": 84.5, "rupees": 1690000}, {"emi": 35082}], \
        f"both tools should be run, each with the model's arguments; the tool messages were {tool_messages(llm.calls[2])}"
    assert llm.calls[2]["messages"][5]["tool_call_id"] == "call_2", "every tool message carries the id of the request it answers"
    assert answer["reply"] == "The EMI would be 35,082 rupees a month."
    assert answer.get("tools_used") == ["to_rupees", "emi"], f'return the names of the tools, in order, under "tools_used"; got {answer}'


def test_step2_every_round_is_billed_and_the_model_may_ask_again(api, branch, monkeypatch):
    need(api, "tool_loop", 2)
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 20000, "currency": "USD"}), wants("emi", {"amount": 1690000, "annual_rate": 9, "years": 5}), "35,082 rupees."])
    answer = llm.say(DOLLARS)
    assert [call.get("tool_choice") for call in llm.calls[:2]] == ["auto", "auto"], \
        'inside the loop every call uses tool_choice "auto": after a result the model may ask for another tool. ' + behind(2)
    assert answer["prompt_tokens"] == 300, f"three calls were made: add the tokens of every call; got {answer['prompt_tokens']}"
    assert answer["messages_sent"] == 6, "messages_sent is len(messages) at the end: system, user and two rounds of two messages"


def test_step2_no_tool_one_call_and_the_history_stays_clean(api, branch, monkeypatch):
    need(api, "tool_loop", 2)
    llm = Pretend(monkeypatch, api, ["A fixed deposit is money kept for a fixed time.", wants("get_loan", {"customer_id": "C1001"}), "You owe 29,40,000 rupees."])
    answer = llm.say("What is a fixed deposit?")
    assert len(llm.calls) == 1 and answer.get("tools_used") == [], f"no tool was asked for: one call, and tools_used is an empty list; got {answer}"
    llm.say("I am customer C1001. How much do I still owe?")
    assert [m["role"] for m in api.sessions["s1"]] == ["user", "assistant", "user", "assistant"], \
        "the history holds questions and final answers only; the requests and tool results are working papers of one turn"
    assert tool_messages(llm.calls[2]) == [KAVYA]


# ---- step 3: the limit ----

def test_step3_a_model_that_never_stops_is_stopped(api, branch, monkeypatch):
    limit = need(api, "MAX_ROUNDS", 3)
    assert 2 <= limit <= 6, f"MAX_ROUNDS should be a small number (the class uses 4); it is {limit}"
    llm = Pretend(monkeypatch, api, [])
    answer = llm.say("I am customer C1001. How much do I still owe?")
    assert len(llm.calls) == limit + 1, f"with MAX_ROUNDS = {limit}: {limit} calls that may ask, and one last call that must answer; there were {len(llm.calls)}"
    assert llm.calls[-1].get("tool_choice") == "none", 'when the rounds are used up, the last call uses tool_choice "none": the model must answer'
    assert answer["reply"] == "I could not finish that. Please ask at the branch.", "the customer gets the text of the last call, not a 500"
    assert answer["prompt_tokens"] == 100 * (limit + 1) and len(answer["tools_used"]) == limit


def test_step3_the_limit_is_the_constant(api, branch, monkeypatch):
    need(api, "MAX_ROUNDS", 3)
    monkeypatch.setattr(api, "MAX_ROUNDS", 2)
    llm = Pretend(monkeypatch, api, [])
    llm.say("I am customer C1001. How much do I still owe?")
    assert len(llm.calls) == 3, "the loop should read MAX_ROUNDS: with MAX_ROUNDS = 2 there are 2 rounds and one last call"


def test_step3_a_normal_chain_is_not_cut(api, branch, monkeypatch):
    need(api, "MAX_ROUNDS", 3)
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 20000, "currency": "USD"}), wants("emi", {"amount": 1690000, "annual_rate": 9, "years": 5}), "35,082 rupees."])
    answer = llm.say(DOLLARS)
    assert len(llm.calls) == 3 and answer["reply"] == "35,082 rupees.", "a model that stops by itself needs no extra call"
    assert all(call.get("tool_choice") == "auto" for call in llm.calls)


# ---- step 4: the trace ----

def test_step4_the_trace_tells_the_story_of_the_turn(api, branch, monkeypatch):
    need(api, "tool_loop", 2)
    arguments = json.dumps({"amount": 1690000, "annual_rate": 9, "years": 5})
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 20000, "currency": "USD"}), wants("emi", arguments), "35,082 rupees."])
    answer = llm.say(DOLLARS)
    if not answer.get("trace"):
        pytest.fail("the trace is empty although tools were used. The line that fills it is step 4. " + behind(4))
    trace = answer["trace"]
    assert [step["round"] for step in trace] == [1, 2], f"one entry per round, numbered from 1; got {trace}"
    assert [step["tool"] for step in trace] == ["to_rupees", "emi"]
    assert trace[1]["arguments"] == arguments, "arguments: the text exactly as the model sent it"
    assert trace[0]["result"] == {"currency": "USD", "rate": 84.5, "rupees": 1690000} and trace[1]["result"] == {"emi": 35082}, \
        "result: what our function returned, as a dict"


def test_step4_an_error_is_in_the_trace_and_no_tool_means_an_empty_trace(api, branch, monkeypatch):
    need(api, "tool_loop", 2)
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 500, "currency": "gbp"}), wants("to_rupees", {"amount": 500, "currency": "GBP"}), "53,650 rupees.", "Hello."])
    answer = llm.say("How many rupees is 500 pounds?")
    if not answer.get("trace"):
        pytest.fail("the trace is empty although tools were used. The line that fills it is step 4. " + behind(4))
    assert answer["trace"][0]["result"] == {"error": "no rate for gbp"}, "the first try failed, and the trace shows why"
    assert answer["trace"][1]["result"]["rupees"] == 53650, "the model read the error and asked again: only a loop can do that"
    assert llm.say("Hello")["trace"] == [], "a turn without a tool has an empty trace"


# ---- step 5: a tool that changes something ----

def test_step5_open_application_creates_a_record_at_the_branch(tools, branch):
    open_application = need(tools, "open_application", 5)
    assert open_application("Fatima Sheikh", 200000) == {"id": "BR-1", "name": "Fatima Sheikh", "amount": 200000}, \
        "open_application should POST name and amount to /applications and return the branch's answer"
    assert len(branch) == 1 and branch[0].name == "Fatima Sheikh", "the branch should now hold one application"
    refused = open_application("Fatima Sheikh", -5)
    assert "error" in refused and "422" in refused["error"], f"the branch refuses an amount of -5 with 422: return an error dict that names the status; got {refused}"
    assert len(branch) == 1, "a refused application creates nothing"


def test_step5_the_fourth_tool_is_described_and_available(api):
    names = [tool["function"]["name"] for tool in need(api, "TOOLS", 1)]
    if "open_application" not in names:
        pytest.fail("TOOLS does not offer open_application yet. Step 5, first half: add WRITE_TOOL to TOOLS and the function to AVAILABLE. " + behind(5))
    assert api.TOOLS[names.index("open_application")]["function"]["parameters"]["required"] == ["name", "amount"]
    assert set(api.AVAILABLE) == {"get_loan", "emi", "to_rupees", "open_application"}, f"AVAILABLE should map the four names to the four functions; it has {sorted(api.AVAILABLE)}"


def test_step5_a_tool_that_writes_runs_once_in_a_turn(api, tools, branch, monkeypatch):
    need(tools, "open_application", 5)
    once = need(api, "ONCE_PER_TURN", 5)
    assert "open_application" in once, f"ONCE_PER_TURN should name open_application; it is {once}"
    allowed = need(api, "allowed", 5)
    assert allowed("open_application", []) is True, "the first request for a tool that writes is allowed"
    assert allowed("open_application", ["get_loan", "open_application"]) is False, "allowed should give back False for a tool of ONCE_PER_TURN that already ran in this turn. " + behind(5)
    request = {"name": "Fatima Sheikh", "amount": 200000}
    llm = Pretend(monkeypatch, api, [wants("open_application", request, "call_1"), wants("open_application", request, "call_2"), "Your application BR-1 is open."])
    answer = llm.say("Please open a loan application for Fatima Sheikh for 2 lakh.")
    if "open_application" not in api.AVAILABLE:
        pytest.fail("open_application is not in AVAILABLE yet: step 5, first half. " + behind(5))
    assert len(branch) == 1, f"the model asked twice, and the branch should hold ONE application; it holds {len(branch)}"
    assert answer["trace"][0]["result"]["id"] == "BR-1"
    assert answer["trace"][1]["result"] == {"error": "open_application was already done in this turn"}, \
        f"the second request is not run; the model gets an error it can read; got {answer['trace'][1]['result']}"
    assert answer["tools_used"] == ["open_application", "open_application"], "tools_used lists what the model asked for, also the request we refused"


def test_step5_a_tool_that_reads_may_run_again(api, tools, branch, monkeypatch):
    need(api, "ONCE_PER_TURN", 5)
    llm = Pretend(monkeypatch, api, [wants("to_rupees", {"amount": 100, "currency": "USD"}), wants("to_rupees", {"amount": 100, "currency": "EUR"}), "8,450 and 9,120 rupees."])
    answer = llm.say("How many rupees is 100 dollars, and 100 euros?")
    assert [step["result"]["rupees"] for step in answer["trace"]] == [8450, 9120], "reading twice is harmless: to_rupees is not in ONCE_PER_TURN"
