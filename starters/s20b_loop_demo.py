r"""Session 20b demo: the tool loop, call by call, in YOUR endpoint. Run it from the adv-genai folder:

    uv run python starters\s20b_loop_demo.py

Your branch API must be running (Terminal A, inside mywork):  uv run uvicorn branch_api:app --port 8008
The tools of today call it, and this demo lets them.

The real LLM words its answers differently every time, so this demo puts a pretend LLM in place
of the real one in YOUR mywork\chat_api.py. Nothing is sent to the internet and no key is used.

The pretend LLM follows fixed rules, so that you can see what YOUR code does with each case:
    1. It may ask for a tool ONLY if that tool is in the tools it was offered, and only when tool_choice is "auto".
    2. It asks for one tool at a time. After a tool result it asks for the next tool it needs, if it may.
    3. It cannot calculate. When it needs a tool and may not ask, it says so, or it guesses (and says that it guesses).
    4. When it has what it needs, it words its answer from the tool results and from nothing else.
The last three questions play a model that misbehaves, the way real models do from time to time:
it writes an argument wrongly, it keeps asking for the same tool, and it asks twice for a tool that changes something.

Run it after step 1, step 2, step 3 and twice in step 5, and watch what changes.
"""
import json
import os
import sys
import warnings
from pathlib import Path
from types import SimpleNamespace

import httpx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mywork"))
os.environ.setdefault("API_KEY", "not-a-real-key")

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

import bank_tools
import chat_api

if not hasattr(bank_tools, "to_rupees") or "to_rupees" not in getattr(chat_api, "AVAILABLE", {}):
    sys.exit("There is no to_rupees in your mywork\\bank_tools.py and in AVAILABLE yet. Run this demo after step 1 or later.")
try:
    httpx.get(bank_tools.BRANCH + "/health", timeout=3)
except httpx.HTTPError:
    sys.exit(f"Your branch API does not answer at {bank_tools.BRANCH}. Start it first (Terminal A, inside mywork):\n"
             "    uv run uvicorn branch_api:app --port 8008")

STOP_AFTER = 10  # the demo ends a question after this many calls, so that a loop without a limit does not run for ever
log = []


def rupees(number):
    """2940000 becomes 29,40,000: the Indian way of grouping digits."""
    digits = str(number)
    head, tail = digits[:-3], digits[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    if head:
        groups.insert(0, head)
    return ",".join(groups + [tail])


def request(name, arguments):
    call = SimpleNamespace(id=f"call_{len(log) + 1}", type="function", function=SimpleNamespace(name=name, arguments=json.dumps(arguments)))
    return SimpleNamespace(content=None, tool_calls=[call])


def text(content):
    return SimpleNamespace(content=content, tool_calls=None)


def decide(messages, offered, tool_choice):
    users = [number for number, message in enumerate(messages) if message["role"] == "user"]
    question = messages[users[-1]]["content"]
    results = [json.loads(message["content"]) for message in messages[users[-1]:] if message["role"] == "tool"]
    last = results[-1] if results else {}
    may_ask = tool_choice == "auto"

    if "US dollars" in question:                                    # needs two tools, one after the other
        if not results and may_ask:
            return request("to_rupees", {"amount": 20000, "currency": "USD"})
        if "rupees" in last and may_ask:
            return request("emi", {"amount": last["rupees"], "annual_rate": 9, "years": 5})
        if "rupees" in last:                                        # rule 3: it needs emi and may not ask
            return text(f"My guess is about 37,000 rupees a month, on a loan of {rupees(last['rupees'])} rupees. I cannot calculate an EMI exactly.")
        if "emi" in last:
            return text(f"The EMI would be {rupees(last['emi'])} rupees a month, on a loan of {rupees(results[0]['rupees'])} rupees.")
        return text("I am sorry, I could not get that for you.")

    if "pounds" in question:                                        # misbehaves: the currency in small letters
        if not results and may_ask:
            return request("to_rupees", {"amount": 500, "currency": "gbp"})
        if "error" in last and may_ask and len(results) == 1:       # it reads the error and corrects itself
            return request("to_rupees", {"amount": 500, "currency": "GBP"})
        if "rupees" in last:
            return text(f"500 pounds is {rupees(last['rupees'])} rupees at today's rate of {last['rate']}.")
        return text("I am sorry, I could not get the rate for that currency.")

    if "keeps asking" in question:                                  # misbehaves: it never stops by itself
        if may_ask:
            return request("get_loan", {"customer_id": "C1001"})
        return text(f"{last['customer']}, you still owe {rupees(last['outstanding'])} rupees on your {last['product']}.")

    if "application" in question:                                   # misbehaves: it asks twice for a tool that writes
        if "open_application" not in offered:
            return text("I cannot open an application from here. Please visit your branch.")
        if len(results) < 2 and may_ask:
            return request("open_application", {"name": "Fatima Sheikh", "amount": 200000})
        opened = [result for result in results if "id" in result]
        if opened:
            return text(f"Your application {opened[-1]['id']} for {rupees(opened[-1]['amount'])} rupees is open.")
        return text("I am sorry, I could not open the application.")

    return text("A fixed deposit is money you keep with the bank for a fixed time at a fixed rate.")


async def create(**kwargs):
    if len(log) >= STOP_AFTER:
        raise RuntimeError("stopped by the demo")
    messages = [dict(m) for m in kwargs["messages"]]
    offered = [tool["function"]["name"] for tool in kwargs.get("tools", [])]
    choice = kwargs.get("tool_choice", "auto") if offered else "none"
    words = len(" ".join(str(m.get("content") or m.get("tool_calls")) for m in messages).split())
    answer = decide(messages, offered, choice)
    log.append((messages, kwargs.get("tool_choice", "not set"), answer, words))
    return SimpleNamespace(choices=[SimpleNamespace(message=answer)], usage=SimpleNamespace(prompt_tokens=words))


chat_api.client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
chat_api.MEMORY = "full"
http = TestClient(chat_api.app, raise_server_exceptions=False)

QUESTIONS = [
    "What is a fixed deposit?",
    "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?",
    "How many rupees is 500 pounds? (the model writes the currency in small letters)",
    "I am customer C1001. How much do I still owe? (the model keeps asking)",
    "Please open a loan application for Fatima Sheikh for 2 lakh. (the model asks twice)",
]

print("tools offered: " + ", ".join(tool["function"]["name"] for tool in chat_api.TOOLS))
results = []
for number, question in enumerate(QUESTIONS, start=1):
    log.clear()
    print(f"\nQUESTION {number}: {question}")
    response = http.post("/chat", json={"session_id": f"demo-{number}", "message": question})
    for count, (messages, choice, answer, words) in enumerate(log, start=1):
        if count == 6 and len(log) > 7:
            print(f"  ...     calls 6 to {len(log) - 1}: the same again, each one longer")
        if 6 <= count < len(log) and len(log) > 7:
            continue
        print(f"  call {count:<2} we send {len(messages):>2} messages, {words:>3} words   | tool_choice: {choice}")
        if messages[-1]["role"] == "tool":
            print(f"          the tool message says: {messages[-1]['content']}")
        if answer.tool_calls:
            call = answer.tool_calls[0]
            print(f"          the model ASKS: {call.function.name}  {call.function.arguments}")
        else:
            print(f"          the model answers: {answer.content}")
    if response.status_code != 200:
        if len(log) >= STOP_AFTER:
            print(f"  The demo stopped this question after {STOP_AFTER} calls: the model would ask for ever, and your loop has no limit.")
            results.append((number, f"{STOP_AFTER}+", "-", "no answer: the loop never ends"))
        else:
            print(f"  POST /chat answered {response.status_code}: the server crashed on this request")
            results.append((number, len(log), "-", f"{response.status_code} ERROR"))
        continue
    body = response.json()
    results.append((number, len(log), body["prompt_tokens"], body["reply"][:62]))

print("\nquestion   calls   words in   what the customer got")
for number, calls, words, got in results:
    print(f"{number:>8}   {calls:>5}   {words:>8}   {got}")
