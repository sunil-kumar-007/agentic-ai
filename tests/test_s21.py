r"""Session 21 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s21.py -k step3     only what you built in step 3
    uv run pytest tests/test_s21.py              everything: 14 passed

The tests read YOUR files in mywork: lc_chat.py (it starts as a copy of starters\s21_lc_chat.py; you fill in
the places marked YOUR CODE) and bank_tools.py (your finished file of Session 20b).
They start a pretend LLM and a pretend branch service on free ports of your own laptop and point your model
object at the pretend LLM. So they cost nothing, need no internet and no key, your .env is not read,
and your own servers do not have to be running.
They check what your CODE sends and does. Whether the real model asks for the right tools in the right order,
only your own runs of lc_chat.py can tell you.
"""
import importlib
import json
import os
import socket
import sys
import threading
import time
from pathlib import Path

import dotenv
import pytest
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))

DOLLARS = "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?"
KAVYA = {"customer": "Kavya Reddy", "product": "home loan", "outstanding": 2940000, "emi": 27800, "emi_day": 5}


def behind(step):
    return f"Catch up: Copy-Item -Recurse -Force catchup\\s21\\step{step}\\* mywork\\"


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def serve(app):
    port = free_port()
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(200):
        if server.started:
            break
        time.sleep(0.05)
    return server, f"http://127.0.0.1:{port}"


# ---- a pretend branch service: the two endpoints of your branch_api.py that the tools call ----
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


# ---- a pretend LLM: it speaks the HTTP of the provider, answers from a script and keeps every request ----
pretend_llm = FastAPI()
script = []   # what the pretend LLM answers, in order: a string (an answer) or the result of wants(...) (a request for a tool)
calls = []    # every request body that arrived


def wants(name, arguments, call_id=None):
    """What a model sends back when it asks for a tool: no text, and one tool call."""
    return {"name": name, "arguments": json.dumps(arguments), "id": call_id}


@pretend_llm.post("/v1/chat/completions")
async def completions(request: Request):
    body = await request.json()
    calls.append(body)
    if len(calls) > 12:
        return JSONResponse(status_code=400, content={"error": {"message": "more than 12 calls to the model for one question: this loop has no limit", "type": "test"}})
    if body.get("tool_choice") == "none" or not body.get("tools"):
        item = "I could not finish that. Please ask at the branch."
        if script and isinstance(script[0], str):
            item = script.pop(0)
    elif script:
        item = script.pop(0)
    else:  # the script is used up: a model that never stops asking
        item = wants("get_loan", {"customer_id": "C1001"})
    if isinstance(item, str):
        message = {"role": "assistant", "content": item}
    else:
        call = {"id": item["id"] or f"call_{len(calls)}", "type": "function", "function": {"name": item["name"], "arguments": item["arguments"]}}
        message = {"role": "assistant", "content": None, "tool_calls": [call]}
    choice = {"index": 0, "message": message, "finish_reason": "tool_calls" if message.get("tool_calls") else "stop"}
    return {"id": "pretend", "object": "chat.completion", "created": 0, "model": body["model"], "choices": [choice],
            "usage": {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110}}


@pytest.fixture(scope="session")
def servers():
    branch_server, branch_url = serve(pretend_branch)
    llm_server, llm_url = serve(pretend_llm)
    yield {"branch": branch_url, "llm": llm_url + "/v1"}
    branch_server.should_exit = True
    llm_server.should_exit = True


@pytest.fixture(scope="module")
def lc(servers):
    """YOUR mywork/lc_chat.py, with its model object pointed at the pretend LLM. Your .env is not read."""
    if not (MYWORK / "lc_chat.py").exists():
        pytest.fail("mywork/lc_chat.py not found. Copy the starter: copy starters\\s21_lc_chat.py mywork\\lc_chat.py")
    if not (MYWORK / "bank_tools.py").exists():
        pytest.fail("mywork/bank_tools.py not found. lc_chat.py uses your Session 20b file. Copy it: copy catchup\\s20b\\step5\\bank_tools.py mywork\\bank_tools.py")
    try:
        importlib.import_module("langchain_openai")
    except ImportError:
        pytest.fail("The package langchain-openai is not installed. In the adv-genai folder: git pull, then uv sync")
    old_values = {name: os.environ.get(name) for name in ("BASE_URL", "API_KEY", "MODEL")}
    old_load = dotenv.load_dotenv
    os.environ.update({"BASE_URL": servers["llm"], "API_KEY": "not-a-real-key", "MODEL": "pretend-model"})
    dotenv.load_dotenv = lambda *args, **kwargs: False
    try:
        sys.modules.pop("lc_chat", None)
        module = importlib.import_module("lc_chat")
    finally:
        dotenv.load_dotenv = old_load
        for name, value in old_values.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value
    return module


@pytest.fixture
def llm(lc, servers, monkeypatch):
    """A fresh script for the pretend LLM, and the student's tools pointed at the pretend branch service."""
    bank_tools = importlib.import_module("bank_tools")
    if not hasattr(bank_tools, "BRANCH") or not hasattr(bank_tools, "open_application"):
        pytest.fail("your mywork/bank_tools.py is not the finished file of Session 20b. Copy it: copy catchup\\s20b\\step5\\bank_tools.py mywork\\bank_tools.py")
    monkeypatch.setattr(bank_tools, "BRANCH", servers["branch"])
    applications.clear()
    script.clear()
    calls.clear()
    return script


def need(module, name, step):
    value = getattr(module, name, None)
    if value is None:
        pytest.fail(f"{name} is missing or still None in your lc_chat.py. It belongs to step {step}. " + behind(step))
    return value


def roles(call):
    return [message["role"] for message in call["messages"]]


def tool_messages(call):
    found = []
    for message in call["messages"]:
        if message["role"] == "tool":
            try:
                found.append(json.loads(message["content"]))
            except ValueError:
                found.append(message["content"])
    return found


# ---- step 1: the model is an object ----

def test_step1_llm_is_a_chat_model_built_from_env(lc):
    from langchain_openai import ChatOpenAI
    llm_object = need(lc, "llm", 1)
    assert isinstance(llm_object, ChatOpenAI), f"llm should be a ChatOpenAI object; it is {type(llm_object).__name__}. " + behind(1)
    assert llm_object.model_name == "pretend-model", \
        f'take the model name from .env: model=os.getenv("MODEL"); your llm has the name {llm_object.model_name!r}'
    assert llm_object.temperature == 0, f"give the model temperature=0, as in every session so far; yours has {llm_object.temperature}"


def test_step1_say_sends_two_messages_and_gives_back_the_text(lc, llm):
    need(lc, "llm", 1)
    llm.append("A fixed deposit is money kept for a fixed time.")
    answer = lc.say("What is a fixed deposit?")
    assert len(calls) == 1, f"say makes one call to the model; there were {len(calls)}. " + behind(1)
    assert roles(calls[0]) == ["system", "user"], \
        f"say sends two messages: SystemMessage(SYSTEM) and HumanMessage(question); the roles that arrived were {roles(calls[0])}"
    assert calls[0]["messages"][0]["content"] == lc.SYSTEM and calls[0]["messages"][1]["content"] == "What is a fixed deposit?"
    assert answer == "A fixed deposit is money kept for a fixed time.", \
        f"say gives back the text of the reply: reply.content (a string, not the whole AIMessage); got {answer!r}"
    assert "tools" not in calls[0], "say is a plain call: it uses llm, not the model with tools"


# ---- step 2: prompt | model | parser ----

def test_step2_the_chain_fills_the_blanks_and_gives_back_text(lc, llm):
    need(lc, "chain", 2)
    llm.append("An EMI is the fixed amount you pay back every month.")
    answer = lc.explain("EMI", "a college student")
    assert isinstance(answer, str), \
        f"the chain ends with StrOutputParser(), so it gives back a string; got {type(answer).__name__}. chain = prompt | llm | StrOutputParser(). " + behind(2)
    assert answer == "An EMI is the fixed amount you pay back every month."
    sent = calls[0]["messages"]
    assert roles(calls[0]) == ["system", "user"], f"the prompt has a system and a human message; the roles that arrived were {roles(calls[0])}"
    assert "EMI" in sent[1]["content"] and "a college student" in sent[1]["content"] and "{" not in sent[1]["content"], \
        f"the two blanks of the prompt should be filled in before the call; the model received: {sent[1]['content']!r}"


def test_step2_the_chain_has_three_parts_in_the_right_order(lc):
    chain = need(lc, "chain", 2)
    parts = [type(part).__name__ for part in getattr(chain, "steps", [])]
    assert parts == ["ChatPromptTemplate", "ChatOpenAI", "StrOutputParser"], \
        f"the chain is prompt | llm | StrOutputParser(), in this order; yours has the parts {parts}"


# ---- step 3: a function becomes a tool ----

def test_step3_emi_is_a_tool_and_its_description_comes_from_the_function(lc):
    from langchain_core.utils.function_calling import convert_to_openai_tool
    emi = getattr(lc, "emi", None)
    if not hasattr(emi, "name"):
        pytest.fail("emi is still a plain function. Put @tool(parse_docstring=True) on the line above def emi. " + behind(3))
    described = convert_to_openai_tool(emi)["function"]
    assert described["name"] == "emi" and described["description"] == "Calculate the monthly EMI in rupees for a loan."
    properties = described["parameters"]["properties"]
    for name in ("amount", "annual_rate", "years"):
        assert properties.get(name, {}).get("type") == "number", \
            f'the parameter {name} has no type "number" in the description that goes to the model. Write the types in the def line: {name}: float. Got {properties.get(name)}'
        assert properties[name].get("description"), f"the parameter {name} lost its description: keep the Args: lines of the docstring as they are"
    assert described["parameters"]["required"] == ["amount", "annual_rate", "years"]


def test_step3_the_tool_runs_your_function_and_checks_the_arguments(lc):
    emi = getattr(lc, "emi", None)
    if not hasattr(emi, "invoke"):
        pytest.fail("emi is still a plain function. Put @tool(parse_docstring=True) on the line above def emi. " + behind(3))
    assert emi.invoke({"amount": 1000000, "annual_rate": 9, "years": 5}) == {"emi": 20758}, \
        "the tool should call bank_tools.emi and give back its dict: 10 lakh at 9 percent for 5 years is 20,758"
    with pytest.raises(Exception):
        emi.invoke({"amount": "ten lakh", "annual_rate": 9, "years": 5})


def test_step3_four_tools_are_on_offer(lc):
    names = [getattr(one, "name", "?") for one in need(lc, "TOOLS", 3)]
    assert names == ["get_loan", "emi", "to_rupees", "open_application"], \
        f"TOOLS should hold four tools in this order: get_loan, emi, to_rupees, open_application; yours has {names}. Add emi after get_loan. " + behind(3)
    assert sorted(lc.BY_NAME) == sorted(names)


# ---- step 4: the loop by hand, with LangChain's pieces ----

def test_step4_two_tools_in_a_row_and_then_the_answer(lc, llm):
    need(lc, "llm_with_tools", 4)
    llm.extend([wants("to_rupees", {"amount": 20000, "currency": "USD"}, "call_1"),
                wants("emi", {"amount": 1690000, "annual_rate": 9, "years": 5}, "call_2"),
                "The EMI would be 35,082 rupees a month."])
    result = lc.ask(DOLLARS)
    assert isinstance(result, tuple) and len(result) == 2, f"ask gives back two things: ai.content and messages; got {result!r}"
    answer, messages = result
    assert answer != "ask is not written yet", "the six lines of step 4 are not written yet in ask. " + behind(4)
    assert len(calls) == 3, f"the model asked twice and then answered: that is three calls; there were {len(calls)}. " + behind(4)
    assert roles(calls[2]) == ["system", "user", "assistant", "tool", "assistant", "tool"], \
        f"the third call should carry both rounds; it sent {roles(calls[2])}. Did you add ai to messages before the tool results?"
    assert tool_messages(calls[2]) == [{"currency": "USD", "rate": 84.5, "rupees": 1690000}, {"emi": 35082}], \
        f"both tools should be run, each with the model's arguments; the tool messages were {tool_messages(calls[2])}"
    assert calls[2]["messages"][5]["tool_call_id"] == "call_2", "every tool message carries the id of the request it answers"
    assert answer == "The EMI would be 35,082 rupees a month."
    assert [type(message).__name__ for message in messages] == ["SystemMessage", "HumanMessage", "AIMessage", "ToolMessage", "AIMessage", "ToolMessage", "AIMessage"], \
        f"messages should hold the whole turn, the last answer included; it holds {[type(message).__name__ for message in messages]}"


def test_step4_the_tools_are_offered_to_the_model(lc, llm):
    need(lc, "llm_with_tools", 4)
    llm.append("A fixed deposit is money kept for a fixed time.")
    answer, messages = lc.ask("What is a fixed deposit?")
    assert len(calls) == 1 and answer == "A fixed deposit is money kept for a fixed time.", "no tool was asked for: one call, and the text comes back"
    offered = [one["function"]["name"] for one in calls[0].get("tools", [])]
    assert offered == ["get_loan", "emi", "to_rupees", "open_application"], \
        f"the call should offer the four tools: llm_with_tools = llm.bind_tools(TOOLS); the request offered {offered}. " + behind(4)


def test_step4_a_model_that_never_stops_is_stopped_and_the_customer_gets_an_answer(lc, llm, capsys):
    need(lc, "llm_with_tools", 4)
    answer, messages = lc.ask("I am customer C1001. How much do I still owe?")
    assert len(calls) == lc.MAX_ROUNDS + 1, \
        f"with MAX_ROUNDS = {lc.MAX_ROUNDS} a model that keeps asking gets {lc.MAX_ROUNDS + 1} calls; there were {len(calls)}. Call the model with pick_model(rounds). " + behind(4)
    assert calls[-1].get("tool_choice") == "none", 'the last call should use tool_choice "none": pick_model does that at the limit'
    assert answer == "I could not finish that. Please ask at the branch."
    assert tool_messages(calls[-1]) == [KAVYA] * lc.MAX_ROUNDS
    assert "LIMIT" in capsys.readouterr().out


def test_step4_a_tool_that_writes_runs_once_and_a_failing_tool_is_a_result(lc, llm):
    need(lc, "llm_with_tools", 4)
    llm.extend([wants("open_application", {"name": "Fatima Sheikh", "amount": 200000}),
                wants("open_application", {"name": "Fatima Sheikh", "amount": 200000}),
                wants("emi", {"amount": "ten lakh", "annual_rate": 9, "years": 5}),
                wants("close_account", {"customer_id": "C1001"}),
                "Your application BR-1 is open."])
    answer, messages = lc.ask("Please open a loan application for Fatima Sheikh for 2 lakh.")
    assert answer == "Your application BR-1 is open."
    assert len(applications) == 1, f"the model asked twice for open_application; the branch should have ONE application, it has {len(applications)}"
    results = tool_messages(calls[-1])
    assert results[0]["id"] == "BR-1" and "already done" in results[1]["error"]
    assert "emi failed" in results[2]["error"], f"wrong arguments must come back as an error result, not as a crash; got {results[2]}"
    assert results[3] == {"error": "no tool close_account"}


# ---- step 5: the loop in one line, and our two rules ----

def test_step5_the_agent_runs_the_same_loop(lc, llm):
    need(lc, "agent", 5)
    llm.extend([wants("to_rupees", {"amount": 20000, "currency": "USD"}, "call_1"),
                wants("emi", {"amount": 1690000, "annual_rate": 9, "years": 5}, "call_2"),
                "The EMI would be 35,082 rupees a month."])
    answer, messages = lc.ask_agent(DOLLARS)
    assert answer == "The EMI would be 35,082 rupees a month."
    assert len(calls) == 3 and roles(calls[2]) == ["system", "user", "assistant", "tool", "assistant", "tool"], \
        f"LangChain's loop should make the same three calls as yours; there were {len(calls)}. " + behind(5)
    assert calls[0]["messages"][0]["content"] == lc.SYSTEM, "give the agent our system prompt: system_prompt=SYSTEM"
    offered = [one["function"]["name"] for one in calls[0].get("tools", [])]
    assert offered == ["get_loan", "emi", "to_rupees", "open_application"], f"give the agent the list TOOLS; the request offered {offered}"
    assert tool_messages(calls[2]) == [{"currency": "USD", "rate": 84.5, "rupees": 1690000}, {"emi": 35082}]


def test_step5_rule_one_the_agent_stops_a_model_that_never_stops(lc, llm):
    need(lc, "agent", 5)
    try:
        answer, messages = lc.ask_agent("I am customer C1001. How much do I still owe?")
    except Exception as problem:
        pytest.fail(f"the agent did not end by itself ({type(problem).__name__}) after {len(calls)} calls to the model: it has no limit. "
                    "Write the first rule into RULES: ModelCallLimitMiddleware(run_limit=MAX_ROUNDS + 1), and give the agent middleware=RULES. " + behind(5))
    assert len(calls) == lc.MAX_ROUNDS + 1, \
        f"with the rule ModelCallLimitMiddleware(run_limit=MAX_ROUNDS + 1) a model that keeps asking gets {lc.MAX_ROUNDS + 1} calls; there were {len(calls)}"
    assert "limit" in answer.lower(), f"at the limit LangChain ends the turn with its own sentence about the limit; got {answer!r}"


def test_step5_rule_two_the_tool_that_writes_runs_once(lc, llm):
    need(lc, "agent", 5)
    llm.extend([wants("open_application", {"name": "Fatima Sheikh", "amount": 200000}),
                wants("open_application", {"name": "Fatima Sheikh", "amount": 200000}),
                "Your application BR-1 is open."])
    answer, messages = lc.ask_agent("Please open a loan application for Fatima Sheikh for 2 lakh.")
    assert len(applications) == 1, \
        f"the model asked twice for open_application; the branch should have ONE application, it has {len(applications)}. " \
        'Write the second rule into RULES: ToolCallLimitMiddleware(tool_name="open_application", run_limit=1). ' + behind(5)
    assert answer == "Your application BR-1 is open."
