"""Session 20 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s20.py -k step3     only what you built in step 3
    uv run pytest tests/test_s20.py              everything: 12 passed

The tests read YOUR files in mywork: chat_api.py and bank_tools.py.
They use a pretend LLM, so they cost nothing and need no internet or key.
They check what your CODE does when a model asks for a tool: what it sends, what it runs and what it keeps.
Whether the real model asks for the right tool, only your own questions in /docs can tell you.
"""
import importlib
import json
import os
import sys
import warnings
from pathlib import Path
from types import SimpleNamespace

import pytest

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))
os.environ.setdefault("API_KEY", "not-a-real-key")

QUESTION = "I am customer C1001. How much do I still owe on my home loan?"
KAVYA = {"customer": "Kavya Reddy", "product": "home loan", "outstanding": 2940000, "emi": 27800, "emi_day": 5}


def behind(step):
    return f"Catch up: Copy-Item -Recurse -Force catchup\\s20\\step{step}\\* mywork\\"


@pytest.fixture(scope="module")
def tools():
    if not (MYWORK / "bank_tools.py").exists():
        pytest.fail("mywork/bank_tools.py not found. It is written in step 1. " + behind(1))
    return importlib.import_module("bank_tools")


@pytest.fixture(scope="module")
def api():
    if not (MYWORK / "chat_api.py").exists():
        pytest.fail("mywork/chat_api.py not found. It is the file of Session 19. " + behind(1))
    return importlib.import_module("chat_api")


def need(module, name, step):
    if not hasattr(module, name):
        pytest.fail(f"there is no {name} in your {module.__name__}.py. It is added in step {step}. " + behind(step))
    return getattr(module, name)


def used(answer):
    """Session 20 reports one name under "tool_used". From Session 20b on it is a list under "tools_used"."""
    if "tools_used" in answer:
        return answer["tools_used"][0] if answer["tools_used"] else None
    return answer.get("tool_used")


def wants(name, arguments, call_id="call_1"):
    """What a model sends back when it asks for a tool: no text, and one tool call."""
    if not isinstance(arguments, str):
        arguments = json.dumps(arguments)
    call = SimpleNamespace(id=call_id, type="function", function=SimpleNamespace(name=name, arguments=arguments))
    return SimpleNamespace(content=None, tool_calls=[call])


class Pretend:
    """A pretend LLM. It answers with the items of `script`, in order, and keeps everything it was sent.
    An item is a string (a normal answer) or the result of wants(...) (a request for a tool)."""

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
        item = self.script.pop(0)
        if isinstance(item, str):
            item = SimpleNamespace(content=item, tool_calls=None)
        return SimpleNamespace(choices=[SimpleNamespace(message=item)], usage=SimpleNamespace(prompt_tokens=100))

    def say(self, message, expect=200):
        response = self.http.post("/chat", json={"session_id": "s1", "message": message})
        assert response.status_code == expect, f"POST /chat answered {response.status_code}, expected {expect}: {response.text}"
        return response.json()


def test_step1_get_loan_reads_the_bank_records(tools):
    get_loan = need(tools, "get_loan", 1)
    assert get_loan("C1001") == KAVYA, f'get_loan("C1001") should return Kavya Reddy\'s record from LOANS; got {get_loan("C1001")}'
    assert get_loan("C1002")["customer"] == "Arjun Mehta", "LOANS should also hold C1002, Arjun Mehta"


def test_step1_an_unknown_customer_is_an_answer_and_not_a_crash(tools):
    get_loan = need(tools, "get_loan", 1)
    assert get_loan("C9999") == {"error": "no customer C9999"}, \
        'for an id that is not in LOANS return {"error": "no customer C9999"}: a dict the model can read, not an exception'


def test_step2_the_tool_is_described_for_the_model(api):
    TOOLS = need(api, "TOOLS", 2)
    names = [tool["function"]["name"] for tool in TOOLS]
    assert "get_loan" in names, f"TOOLS should describe a function named get_loan; it has {names}"
    described = TOOLS[names.index("get_loan")]
    assert described["type"] == "function", 'every tool starts with "type": "function"'
    assert len(described["function"].get("description", "")) > 20, "give get_loan a description: the model chooses a tool by reading it"
    parameters = described["function"]["parameters"]
    assert parameters["type"] == "object" and "customer_id" in parameters["properties"], 'parameters should be an object with the property "customer_id"'
    assert parameters["required"] == ["customer_id"], 'customer_id should be listed under "required"'


def test_step2_the_first_call_offers_the_tools_and_a_normal_answer_still_works(api, monkeypatch):
    need(api, "ask_with_tools", 2)
    llm = Pretend(monkeypatch, api, ["A fixed deposit is money kept for a fixed time."])
    answer = llm.say("What is a fixed deposit?")
    assert llm.calls[0].get("tools") == api.TOOLS, "the call to the model should carry tools=TOOLS"
    assert llm.calls[0].get("tool_choice") == "auto", 'the first call should use tool_choice "auto": the model decides'
    assert answer["reply"] == "A fixed deposit is money kept for a fixed time." and answer["messages_sent"] == 2, \
        f"when the model asks for no tool, POST /chat answers as in Session 19; got {answer}"
    assert len(llm.calls) == 1, "no tool was asked for, so there should be one call only"


def test_step3_the_tool_is_run_and_its_result_is_sent_back(api, monkeypatch):
    need(api, "ask_with_tools", 2)
    llm = Pretend(monkeypatch, api, [wants("get_loan", {"customer_id": "C1001"}), "You still owe 29,40,000 rupees."])
    answer = llm.say(QUESTION)
    assert len(llm.calls) == 2, f"a request for a tool needs a second call that carries the result (step 3); there were {len(llm.calls)} call(s). " + behind(3)
    sent = llm.calls[1]["messages"]
    assert [m["role"] for m in sent] == ["system", "user", "assistant", "tool"], \
        f"the second call should send system, user, assistant (the request), tool (the result); it sent {[m['role'] for m in sent]}"
    request = sent[2]["tool_calls"][0]
    assert request["id"] == "call_1" and request["function"]["name"] == "get_loan", "the assistant message should repeat the model's request: id, name and arguments"
    assert sent[3]["tool_call_id"] == "call_1", "the tool message needs tool_call_id: the id of the request it answers"
    assert json.loads(sent[3]["content"]) == KAVYA, f"the content of the tool message should be the record as JSON text (json.dumps); it was {sent[3]['content']!r}"
    assert answer["reply"] == "You still owe 29,40,000 rupees.", "the reply is the text of the SECOND answer"


def test_step3_the_round_trip_is_bounded_and_billed(api, monkeypatch):
    need(api, "ask_with_tools", 2)
    llm = Pretend(monkeypatch, api, [wants("get_loan", {"customer_id": "C1001"}), "You still owe 29,40,000 rupees."])
    answer = llm.say(QUESTION)
    assert len(llm.calls) == 2, "step 3 is missing. " + behind(3)
    expected = ("none", "auto") if hasattr(api, "tool_loop") else ("none",)  # from Session 20b on the model may ask again, inside a loop with a limit
    assert llm.calls[1].get("tool_choice") in expected, 'the second call should use tool_choice "none": now the model must answer, it cannot ask again'
    assert answer["prompt_tokens"] == 200, "two calls were made: add the tokens of the second call to the first"
    assert answer["messages_sent"] == 4 and used(answer) == "get_loan", \
        f'return len(messages) after the two appends (4) and the name of the tool under "tool_used"; got {answer}'


def test_step3_the_history_keeps_the_question_and_the_final_answer_only(api, monkeypatch):
    need(api, "ask_with_tools", 2)
    llm = Pretend(monkeypatch, api, [wants("get_loan", {"customer_id": "C1001"}), "You still owe 29,40,000 rupees.", "The 5th."])
    llm.say(QUESTION)
    assert len(llm.calls) == 2, "step 3 is missing. " + behind(3)
    assert api.sessions["s1"] == [{"role": "user", "content": QUESTION}, {"role": "assistant", "content": "You still owe 29,40,000 rupees."}], \
        f"the history should hold the question and the final answer, not the tool messages; it holds {api.sessions['s1']}"
    answer = llm.say("And on which day is my EMI?")
    assert answer["messages_sent"] == 4 and used(answer) is None, "a turn without a tool: system, the two stored messages, the question; tool_used is None"


def test_step4_emi_is_calculated_by_python(tools):
    emi = need(tools, "emi", 4)
    assert emi(1000000, 9, 5) == {"emi": 20758}, f"emi(1000000, 9, 5) should return {{'emi': 20758}}; got {emi(1000000, 9, 5)}"
    assert emi(500000, 12, 2) == {"emi": 23537}, f"emi(500000, 12, 2) should return {{'emi': 23537}}; got {emi(500000, 12, 2)}"


def test_step4_two_tools_and_the_right_one_is_run(api, monkeypatch):
    available = need(api, "AVAILABLE", 4)
    assert set(available) >= {"get_loan", "emi"}, f"AVAILABLE should map the two names to the two functions; it has {sorted(available)}"
    assert [tool["function"]["name"] for tool in api.TOOLS][:2] == ["get_loan", "emi"], "TOOLS should now describe get_loan and emi"
    assert api.TOOLS[1]["function"]["parameters"]["required"] == ["amount", "annual_rate", "years"], "emi needs three required parameters: amount, annual_rate, years"
    llm = Pretend(monkeypatch, api, [wants("emi", {"amount": 1000000, "annual_rate": 9, "years": 5}), "The EMI is 20,758 rupees."])
    answer = llm.say("What is the EMI on 10 lakh at 9 percent for 5 years?")
    assert json.loads(llm.calls[1]["messages"][3]["content"]) == {"emi": 20758}, "the model asked for emi, so emi should be run with the model's arguments"
    assert used(answer) == "emi"


def test_step5_a_tool_that_does_not_exist_is_an_answer_for_the_model(api, monkeypatch):
    run_tool = need(api, "run_tool", 5)
    assert run_tool("close_account", "{}") == {"error": "no tool close_account"}, "a name that is not in AVAILABLE: return an error dict, run nothing"
    llm = Pretend(monkeypatch, api, [wants("close_account", {"customer_id": "C1001"}), "I am sorry, I cannot do that."])
    answer = llm.say("Close my account.")
    assert "error" in json.loads(llm.calls[1]["messages"][3]["content"]), "the error goes back to the model as the tool result"
    assert answer["reply"] == "I am sorry, I cannot do that.", "the customer gets an answer, not a 500"


def test_step5_bad_arguments_do_not_crash_the_server(api, monkeypatch):
    run_tool = need(api, "run_tool", 5)
    assert "error" in run_tool("get_loan", "{not json"), "arguments that are not JSON: an error dict"
    assert "error" in run_tool("get_loan", '{"id": "C1001"}'), "a wrong argument name: an error dict"
    assert "error" in run_tool("emi", '{"amount": 100000, "annual_rate": 0, "years": 1}'), "a calculation that fails (a rate of 0 divides by zero): an error dict"
    assert run_tool("get_loan", '{"customer_id": "C1001"}') == KAVYA, "a good request still returns the record"


def test_step5_chat_uses_run_tool(api, monkeypatch):
    need(api, "run_tool", 5)
    llm = Pretend(monkeypatch, api, [wants("get_loan", "{not json"), "Please tell me your customer id."])
    answer = llm.say(QUESTION)
    assert "error" in json.loads(llm.calls[1]["messages"][3]["content"]), "chat should call run_tool, so that broken arguments become an error for the model"
    assert used(answer) == "get_loan" and len(api.sessions["s1"]) == 2
