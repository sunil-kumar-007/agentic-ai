# Starter for Session 20b. From the adv-genai folder:  copy starters\s20b_chat_api.py mywork\chat_api.py
# It is the chat_api.py of Session 20 with the round trip moved into the function tool_loop.
# Look for YOUR CODE: steps 2, 3, 4 and 5. Until you write them it behaves as in Session 20: one round of tools.
"""Session 19: a chat endpoint. The model forgets; our server remembers.
Session 20: the model can ask for a tool; our server runs it.
Session 20b: the model can ask again and again; our server runs the loop and ends it."""

import json
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import APIError, AsyncOpenAI
from pydantic import BaseModel, Field

from bank_tools import emi, get_loan, open_application, to_rupees

load_dotenv(override=True)
client = AsyncOpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))
MODEL = os.getenv("MODEL")

SYSTEM = "You are the assistant of Setu Bank. Answer in one or two short sentences."
SUMMARY_PROMPT = "Summarise this conversation between a customer and Setu Bank in at most three sentences. Keep every name, product, amount and date."
MEMORY = "full"  # "full", "window" or "summary"
KEEP = 4  # the window: how many of the latest messages we send again
MAX_MESSAGES = 6  # with more messages than this in the history, the oldest are folded into the summary
# ---- YOUR CODE: step 3, one line here: MAX_ROUNDS, the most tool rounds in one turn ----
ONCE_PER_TURN = ["open_application"]  # tools that change something: at most once in one turn

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_loan",
            "description": "Look up one customer's loan in the bank's records: product, outstanding amount in rupees, EMI in rupees, EMI day of the month.",
            "parameters": {
                "type": "object",
                "properties": {"customer_id": {"type": "string", "description": "The customer id, for example C1001"}},
                "required": ["customer_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "emi",
            "description": "Calculate the monthly EMI in rupees for a loan.",
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {"type": "number", "description": "The loan amount in rupees, for example 1000000 for 10 lakh"},
                    "annual_rate": {"type": "number", "description": "The interest rate in percent per year, for example 9"},
                    "years": {"type": "number", "description": "The length of the loan in years"},
                },
                "required": ["amount", "annual_rate", "years"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "to_rupees",
            "description": "Convert an amount of foreign currency into rupees at the branch's rate of today.",
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {"type": "number", "description": "The amount in the foreign currency"},
                    "currency": {"type": "string", "description": "The currency code in capital letters: USD, EUR or GBP"},
                },
                "required": ["amount", "currency"],
            },
        },
    },
]
AVAILABLE = {"get_loan": get_loan, "emi": emi, "to_rupees": to_rupees}

WRITE_TOOL = {
    "type": "function",
    "function": {
        "name": "open_application",
        "description": "Open a new loan application at the branch. This creates a record. Use it only when the customer clearly asks to apply.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "The full name of the customer"},
                "amount": {"type": "number", "description": "The loan amount in rupees, a whole number, for example 200000 for 2 lakh"},
            },
            "required": ["name", "amount"],
        },
    },
}
# ---- YOUR CODE: step 5, first half, two lines here: offer the tool that writes ----
# Add WRITE_TOOL to the list TOOLS, and add the function open_application to AVAILABLE under the name "open_application"

app = FastAPI(title="Setu Bank Chat API")
sessions = {}
summaries = {}


class ChatIn(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1)


async def ask(messages):
    try:
        reply = await client.chat.completions.create(model=MODEL, messages=messages)
    except APIError:
        raise HTTPException(status_code=502, detail="the LLM call failed")
    return reply.choices[0].message.content, reply.usage.prompt_tokens


async def ask_with_tools(messages, tool_choice):
    try:
        reply = await client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS, tool_choice=tool_choice)
    except APIError:
        raise HTTPException(status_code=502, detail="the LLM call failed")
    return reply.choices[0].message, reply.usage.prompt_tokens


def run_tool(name, arguments):
    if name not in AVAILABLE:
        return {"error": f"no tool {name}"}
    try:
        return AVAILABLE[name](**json.loads(arguments))
    except Exception as problem:
        return {"error": f"{name} failed: {problem}"}


def choice(rounds):
    """What may the model do in the next call? "auto": it may ask for a tool. "none": it must answer."""
    # ---- YOUR CODE: step 2 and step 3 change this function ----
    # As it stands it is Session 20: after one round of tools the model must answer.
    if rounds >= 1:
        return "none"
    return "auto"


def allowed(name, tools_used):
    """May this tool run now? tools_used holds the names of the tools that ran earlier in this turn."""
    # ---- YOUR CODE: step 5, second half, two lines above the return ----
    # If name is in ONCE_PER_TURN and name is already in tools_used, give back False
    return True


async def tool_loop(messages):
    tokens = 0
    tools_used = []
    trace = []
    while True:
        tool_choice = choice(len(tools_used))
        message, more = await ask_with_tools(messages, tool_choice)
        tokens += more
        if tool_choice == "none" or not message.tool_calls:
            return message.content, tokens, tools_used, trace
        call = message.tool_calls[0]
        if allowed(call.function.name, tools_used):
            result = run_tool(call.function.name, call.function.arguments)
        else:
            result = {"error": f"{call.function.name} was already done in this turn"}
        tools_used.append(call.function.name)
        # ---- YOUR CODE: step 4, one line here ----
        # Add one dict to trace with four keys: "round" (len(tools_used)), "tool" (the name), "arguments" (as the model sent them) and "result"
        request = {"id": call.id, "type": "function", "function": {"name": call.function.name, "arguments": call.function.arguments}}
        messages.append({"role": "assistant", "tool_calls": [request]})
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})


def window(history, keep):
    return history[-keep:]


def build_messages(session_id, question):
    history = sessions[session_id]
    system = SYSTEM
    if MEMORY == "window":
        history = window(history, KEEP)
    if MEMORY == "summary" and session_id in summaries:
        system = SYSTEM + "\nEarlier in this conversation: " + summaries[session_id]
    return [{"role": "system", "content": system}] + history + [question]


async def fold(session_id):
    history = sessions[session_id]
    text = "Summary so far: " + summaries.get(session_id, "nothing yet") + "\n"
    for message in history[:-KEEP]:
        text += message["role"] + ": " + message["content"] + "\n"
    summary, tokens = await ask([{"role": "system", "content": SUMMARY_PROMPT}, {"role": "user", "content": text}])
    summaries[session_id] = summary
    del history[:-KEEP]
    return tokens


@app.post("/chat")
async def chat(chat_in: ChatIn):
    if chat_in.session_id not in sessions:
        sessions[chat_in.session_id] = []
    history = sessions[chat_in.session_id]
    question = {"role": "user", "content": chat_in.message}
    messages = build_messages(chat_in.session_id, question)
    answer, tokens, tools_used, trace = await tool_loop(messages)
    history.append(question)
    history.append({"role": "assistant", "content": answer})
    if MEMORY == "summary" and len(history) > MAX_MESSAGES:
        tokens += await fold(chat_in.session_id)
    return {"reply": answer, "messages_sent": len(messages), "prompt_tokens": tokens, "tools_used": tools_used, "trace": trace}


@app.get("/chat/{session_id}")
def show(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail=f"no session {session_id}")
    return {"session_id": session_id, "summary": summaries.get(session_id, ""), "messages": sessions[session_id]}
