r"""Session 21 demo: your loop and LangChain's loop, call by call. Run it from the adv-genai folder:

    uv run python starters\s21_lc_demo.py

Your branch API must be running (Terminal A, inside mywork):  uv run uvicorn branch_api:app --port 8008
The tools of your lc_chat.py call it, and this demo lets them.

The real LLM words its answers differently every time, so this demo starts a pretend LLM on your own
laptop and points the model object of YOUR mywork\lc_chat.py at it. LangChain sends its requests over
HTTP exactly as it would send them to Groq, and the pretend LLM writes down what arrives.
Nothing is sent to the internet and no key is used: your .env is not read by this demo.

The pretend LLM follows the fixed rules of the Session 20b demo:
    1. It may ask for a tool ONLY if that tool is in the tools it was offered, and not when tool_choice is "none".
    2. It asks for one tool at a time. After a tool result it asks for the next tool it needs, if it may.
    3. It cannot calculate. When it needs a tool and may not ask, it guesses (and says that it guesses).
    4. When it has what it needs, it words its answer from the tool results and from nothing else.
The last two questions play a model that misbehaves: it keeps asking for the same tool,
and it asks twice for a tool that changes something.

Run it after step 4, after the first half of step 5 and after step 5, and watch what changes.
"""
import json
import os
import socket
import sys
import threading
import time
from pathlib import Path

import dotenv
import httpx
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mywork"))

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
    call = {"id": f"call_{len(log) + 1}", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}
    return {"role": "assistant", "content": None, "tool_calls": [call]}


def text(content):
    return {"role": "assistant", "content": content}


def result_of(message):
    try:
        result = json.loads(message["content"])
    except (TypeError, ValueError):
        result = {"error": str(message["content"])}
    return result if isinstance(result, dict) else {"error": str(result)}


def decide(messages, offered, tool_choice):
    users = [number for number, message in enumerate(messages) if message["role"] == "user"]
    question = messages[users[-1]]["content"]
    results = [result_of(message) for message in messages[users[-1]:] if message["role"] == "tool"]
    last = results[-1] if results else {}
    may_ask = tool_choice != "none" and bool(offered)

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

    if "keeps asking" in question:                                  # misbehaves: it never stops by itself
        if may_ask:
            return request("get_loan", {"customer_id": "C1001"})
        return text(f"{last['customer']}, you still owe {rupees(last['outstanding'])} rupees on your {last['product']}.")

    if "application" in question:                                   # misbehaves: it asks twice for a tool that writes
        if len(results) < 2 and may_ask:
            return request("open_application", {"name": "Fatima Sheikh", "amount": 200000})
        opened = [result for result in results if "id" in result]
        if opened:
            return text(f"Your application {opened[-1]['id']} for {rupees(opened[-1]['amount'])} rupees is open.")
        return text("I am sorry, I could not open the application.")

    return text("A fixed deposit is money you keep with the bank for a fixed time at a fixed rate.")


pretend_llm = FastAPI()


@pretend_llm.post("/v1/chat/completions")
async def completions(http_request: Request):
    body = await http_request.json()
    if len(log) >= STOP_AFTER:
        return JSONResponse(status_code=400, content={"error": {"message": "stopped by the demo", "type": "demo"}})
    messages = body["messages"]
    offered = [one["function"]["name"] for one in body.get("tools", [])]
    words = len(" ".join(str(message.get("content") or message.get("tool_calls")) for message in messages).split())
    answer = decide(messages, offered, body.get("tool_choice", "auto"))
    log.append((body, answer, words))
    choice = {"index": 0, "message": answer, "finish_reason": "tool_calls" if answer.get("tool_calls") else "stop"}
    usage = {"prompt_tokens": words, "completion_tokens": 0, "total_tokens": words}
    return {"id": "pretend", "object": "chat.completion", "created": 0, "model": body["model"], "choices": [choice], "usage": usage}


def start_pretend_llm():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(pretend_llm, host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(200):
        if server.started:
            break
        time.sleep(0.05)
    return f"http://127.0.0.1:{port}/v1"


# Point YOUR file at the pretend LLM: its load_dotenv is switched off for this run, and the three values are set here.
os.environ["BASE_URL"] = start_pretend_llm()
os.environ["API_KEY"] = "not-a-real-key"
os.environ["MODEL"] = "pretend-model"
dotenv.load_dotenv = lambda *args, **kwargs: False

import bank_tools
import lc_chat

if getattr(lc_chat, "llm", None) is None or getattr(lc_chat, "llm_with_tools", None) is None:
    sys.exit("Your mywork\\lc_chat.py has no llm_with_tools yet. Run this demo after step 4 or later.")
try:
    httpx.get(bank_tools.BRANCH + "/health", timeout=3)
except httpx.HTTPError:
    sys.exit(f"Your branch API does not answer at {bank_tools.BRANCH}. Start it first (Terminal A, inside mywork):\n"
             "    uv run uvicorn branch_api:app --port 8008")

QUESTIONS = [
    "What is a fixed deposit?",
    "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?",
    "I am customer C1001. How much do I still owe? (the model keeps asking)",
    "Please open a loan application for Fatima Sheikh for 2 lakh. (the model asks twice)",
]


opened_now = []
real_open_application = bank_tools.open_application


def counting_open_application(name, amount):
    """The student's own function, with a counter in front of it: how many applications did the branch really open?"""
    result = real_open_application(name, amount)
    if "id" in result:
        opened_now.append(result["id"])
    return result


bank_tools.open_application = counting_open_application


sent_by_my_loop = {}


def run(function):
    rows = []
    for number, question in enumerate(QUESTIONS, start=1):
        log.clear()
        opened_now.clear()
        print(f"\nQUESTION {number}: {question}")
        try:
            answer, messages = function(question)
            problem = None
        except Exception as error:
            answer, problem = None, error
        sent = [(body["messages"], body.get("tool_choice"), reply) for body, reply, _ in log]
        if function is lc_chat.ask:
            sent_by_my_loop[number] = sent
        same = function is not lc_chat.ask and sent == sent_by_my_loop.get(number)
        if same:
            print(f"  the same {len(log)} call(s) as your loop in PART 1:\n  the same messages went out and the same replies came back, word for word")
        for count, (body, reply, words) in enumerate([] if same else log, start=1):
            if count == 6 and len(log) > 7:
                print(f"  ...     calls 6 to {len(log) - 1}: the same again, each one longer")
            if 6 <= count < len(log) and len(log) > 7:
                continue
            sent = body["messages"]
            print(f"  call {count:<2} we send {len(sent):>2} messages, {words:>3} words   | tool_choice: {body.get('tool_choice', 'auto (not sent: it is the default)')}")
            if sent[-1]["role"] == "tool":
                print(f"          the tool message says: {sent[-1]['content']}")
            if reply.get("tool_calls"):
                call = reply["tool_calls"][0]["function"]
                print(f"          the model ASKS: {call['name']}  {call['arguments']}")
            else:
                print(f"          the model answers: {reply['content']}")
        opened = f"  the branch opened {len(opened_now)} application(s): {', '.join(opened_now)}" if opened_now else ""
        count_opened = len(opened_now)
        if problem is not None and len(log) >= STOP_AFTER:
            print(f"  The demo stopped this question after {STOP_AFTER} calls: the model would ask for ever, and this loop has no limit.")
            rows.append((number, f"{STOP_AFTER}+", "-", "no answer: the loop never ends", count_opened))
        elif problem is not None:
            print(f"  This question ended with an error: {type(problem).__name__}: {str(problem)[:150]}")
            rows.append((number, len(log), "-", f"{type(problem).__name__}: no answer", count_opened))
        else:
            if number == 2 and function is lc_chat.ask:
                print("\n  What LangChain put into the request of call 3 (the messages, as they went over HTTP):")
                for message in log[-1][0]["messages"]:
                    print("    " + json.dumps(message))
            print(f"  the customer reads: {answer}")
            if opened:
                print(opened)
            rows.append((number, len(log), sum(words for _, _, words in log), str(answer), count_opened))
    return rows


def table(rows):
    print("\nquestion   calls   words in   applications opened   what the customer got")
    for number, calls, words, got, count_opened in rows:
        print(f"{number:>8}   {calls:>5}   {words:>8}   {count_opened:>19}   {got[:44]}")


print("tools offered: " + ", ".join(one.name for one in lc_chat.TOOLS))
print("\n" + "=" * 10 + " PART 1 · YOUR LOOP: ask() " + "=" * 10)
mine = run(lc_chat.ask)
table(mine)

if getattr(lc_chat, "agent", None) is None:
    print("\nPART 2 is LangChain's own loop, ask_agent(). It needs step 5: agent is still None in your lc_chat.py.")
    sys.exit()

rules = len(getattr(lc_chat, "RULES", []))
print("\n" + "=" * 10 + f" PART 2 · LANGCHAIN'S LOOP: ask_agent(), with {rules} of our rules " + "=" * 10)
theirs = run(lc_chat.ask_agent)
table(theirs)

print("\n" + "=" * 10 + " SIDE BY SIDE " + "=" * 10)
print(f"           {'YOUR LOOP: ask()':<42}   LANGCHAIN'S LOOP: ask_agent(), {rules} of our rules")
print(f"question   {'calls   opened   the customer reads':<42}   calls   opened   the customer reads")
for (number, calls, _, got, count_opened), (_, calls2, _, got2, count_opened2) in zip(mine, theirs):
    print(f"{number:>8}   {str(calls):>5}   {count_opened:>6}   {got[:23]:<23}   {str(calls2):>5}   {count_opened2:>6}   {got2[:23]}")
