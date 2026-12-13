r"""Session 22 demo: what your Router does when a model fails. Run it from the adv-genai folder:

    uv run python starters\s22_lite_demo.py

A real provider fails when it wants to, not when a class needs it. So this demo starts a pretend provider
on your own laptop, with our two models behind it, and points LiteLLM at it. LiteLLM sends its requests
over HTTP exactly as it would send them to Groq, and the pretend provider writes down every call that arrives.
Nothing is sent to the internet and no key is used: your .env is not read by this demo.

The demo can switch each pretend model into one of four states:
    well    it answers                                      (HTTP 200)
    busy    too many requests in this minute                (HTTP 429)
    down    the provider has a problem                      (HTTP 503)
    gone    this model name does not exist (any more)       (HTTP 404)

It asks the same question in five situations, each with a fresh Router from YOUR make_router():
    PART 1 uses your ask():     what the Router does, call by call         (needs step 3)
    PART 2 uses your answer():  what the customer reads, and your LOG      (needs step 5)

Run it after the first half of step 3, after step 3, and after step 5, and watch what changes.
PART 2 only:   uv run python starters\s22_lite_demo.py 2
The seconds differ a little from run to run: LiteLLM waits a moment before it asks a busy model again.
"""
import os
import socket
import sys
import threading
import time
from pathlib import Path

import dotenv
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mywork"))

SMALL, BIG = "openai/gpt-oss-20b", "openai/gpt-oss-120b"
ANSWERS = {
    SMALL: "A fixed deposit is money you keep with the bank for a fixed time at a fixed rate.",
    BIG: "A fixed deposit is a sum left with the bank for a fixed time at fixed interest.",
}
PROBLEMS = {
    "busy": (429, "Rate limit reached for this model. Please try again in a moment."),
    "down": (503, "The service is not available right now."),
    "gone": (404, "This model does not exist or you do not have access to it."),
}
state = {SMALL: "well", BIG: "well"}
arrived = []  # every call that reached the pretend provider: (model, status code)

pretend_provider = FastAPI()


@pretend_provider.post("/v1/chat/completions")
async def completions(http_request: Request):
    body = await http_request.json()
    model = body["model"]
    how = state.get(model, "gone")
    if how != "well":
        code, message = PROBLEMS[how]
        arrived.append((model, code))
        return JSONResponse(status_code=code, content={"error": {"message": message, "type": "pretend_provider"}})
    arrived.append((model, 200))
    words_in = len(" ".join(str(message.get("content")) for message in body["messages"]).split())
    text = ANSWERS[model]
    usage = {"prompt_tokens": words_in, "completion_tokens": len(text.split()), "total_tokens": words_in + len(text.split())}
    choice = {"index": 0, "message": {"role": "assistant", "content": text}, "finish_reason": "stop"}
    return {"id": "pretend", "object": "chat.completion", "created": 0, "model": model, "choices": [choice], "usage": usage, "service_tier": "on_demand"}


def start_pretend_provider():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(pretend_provider, host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(200):
        if server.started:
            break
        time.sleep(0.05)
    return f"http://127.0.0.1:{port}/v1"


# Point LiteLLM at the pretend provider. Your file's load_dotenv is switched off for this run, and the values are set here.
os.environ["GROQ_API_BASE"] = start_pretend_provider()
os.environ["API_KEY"] = "not-a-real-key"
os.environ["MODEL"] = SMALL
os.environ.pop("BACKUP_MODEL", None)
dotenv.load_dotenv = lambda *args, **kwargs: False

try:
    import lite_chat
except ModuleNotFoundError as problem:
    sys.exit(f"{problem}. Is mywork\\lite_chat.py there (copy starters\\s22_lite_chat.py mywork\\lite_chat.py), and did you run uv sync?")

if lite_chat.MAIN is None:
    sys.exit("Your mywork\\lite_chat.py has no MAIN yet. Run this demo after step 3 or later.")
if not lite_chat.make_router(lite_chat.MAIN, lite_chat.BACKUP).model_list:
    sys.exit("The Router of your mywork\\lite_chat.py has no entries yet. Run this demo after the first half of step 3 or later.")

SITUATIONS = [
    ("1. both models are well", "well", "well", 1),
    ("2. the main model is busy (429)", "busy", "well", 1),
    ("3. the main model is down (503)", "down", "well", 1),
    ("4. the main model is gone (404); two questions, one after the other", "gone", "well", 2),
    ("5. both models are down (503)", "down", "down", 1),
]
SHORT = {SMALL: "main", BIG: "backup"}


def run(part, function):
    rows = []
    for title, main_state, backup_state, questions in SITUATIONS:
        state[SMALL], state[BIG] = main_state, backup_state
        router = lite_chat.make_router(lite_chat.MAIN, lite_chat.BACKUP)
        print(f"\nSITUATION {title}")
        for number in range(1, questions + 1):
            arrived.clear()
            started = time.perf_counter()
            try:
                result = function(router, lite_chat.QUESTION)
                problem = None
            except Exception as error:
                result, problem = None, error
            seconds = time.perf_counter() - started
            if questions > 1:
                print(f"  question {number}:")
            for count, (model, code) in enumerate(arrived, start=1):
                print(f"    call {count}   to {SHORT[model]:<6} ({model})   the provider answers {code}")
            to_main = sum(1 for model, _ in arrived if model == SMALL)
            to_backup = len(arrived) - to_main
            if problem is not None:
                got = f"an ERROR: {type(problem).__name__}"
                print(f"    after {seconds:.1f} s the customer gets {got}")
            elif part == 1:
                got = "an answer from " + SHORT.get(lite_chat.answered_by(result).replace("groq/", ""), "?")
                print(f"    after {seconds:.1f} s: {lite_chat.who(result)}")
                print(f"    the customer reads: {result.choices[0].message.content}")
            else:
                got = "the SORRY sentence" if result == lite_chat.SORRY else "an answer"
                print(f"    after {seconds:.1f} s the customer reads: {result}")
            rows.append((title[:2] + (f" question {number}" if questions > 1 else ""), to_main, to_backup, got))
    return rows


def table(rows):
    print("\nsituation        calls to main   calls to backup   the customer got")
    for name, to_main, to_backup, got in rows:
        print(f"{name:<15}  {to_main:>13}   {to_backup:>15}   {got}")


print(f"main model:   {lite_chat.MAIN}\nbackup model: {lite_chat.BACKUP}")
ONLY = sys.argv[1] if len(sys.argv) > 1 else ""  # "2" as an extra word on the command line: PART 2 only
if ONLY != "2":
    print("\n" + "=" * 10 + " PART 1: YOUR ROUTER, CALL BY CALL: ask() " + "=" * 10)
    table(run(1, lite_chat.ask))

lite_chat.LOG.clear()
state[SMALL], state[BIG] = "well", "well"
if lite_chat.answer(lite_chat.make_router(lite_chat.MAIN, lite_chat.BACKUP), lite_chat.QUESTION) == "answer is not written yet":
    print("\nPART 2 is what the customer reads: your answer(). It needs step 5: answer is not written yet in your lite_chat.py.")
    sys.exit()

lite_chat.LOG.clear()
print("\n" + "=" * 10 + " PART 2: WHAT THE CUSTOMER READS: answer() " + "=" * 10)
table(run(2, lite_chat.answer))

print("\nYOUR LOG: one line for every question of PART 2")
for line in lite_chat.LOG:
    if "error" in line or "rupees" in line:
        lite_chat.show_line(line)
    else:
        print(f"  {line['model']:<25} fallbacks {line['fallbacks']}  seconds {line['seconds']}  (no bill yet: step 4)")
