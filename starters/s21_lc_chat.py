# Starter for Session 21. Copy it into mywork (from the adv-genai folder):  copy starters\s21_lc_chat.py mywork\lc_chat.py
# Your places are marked  # ---- YOUR CODE: step N.  Everything else is given: read it, do not retype it.
r"""Session 21: the chat turn of Session 20b, written again with LangChain.
The model, the prompt, the tools and the loop become objects of a framework. The rules are still ours.

Run one step at a time, from the adv-genai folder:    uv run python mywork\lc_chat.py 1      (then 2, 3, 4, 5)
Steps 4 and 5 use your branch API (Terminal A, inside mywork):   uv run uvicorn branch_api:app --port 8008
"""

import json
import os
import sys

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware, ToolCallLimitMiddleware
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool
from langchain_openai import ChatOpenAI

import bank_tools

load_dotenv(override=True)

SYSTEM = "You are the assistant of Setu Bank. Answer in one or two short sentences."
MAX_ROUNDS = 4  # the most tool rounds in one turn; after that the model must answer (Session 20b)
ONCE_PER_TURN = ["open_application"]  # tools that change something: at most once in one turn (Session 20b)
DOLLARS = "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?"
FARMER = "a farmer who is taking his first tractor loan"


# ======================================================================== step 1: the model is an object
# ---- YOUR CODE: step 1, first place: one line in place of the next line ----
# Make the model object: ChatOpenAI(...) with four things: model, base_url and api_key from .env (os.getenv, as in chat_api.py),
# and temperature=0
llm = None


def say(question):
    """One call to the model, without tools. Gives back the text of the answer."""
    # ---- YOUR CODE: step 1, second place: two lines in place of the next line ----
    # 1. reply = llm.invoke([...]) with a list of two messages: SystemMessage(SYSTEM) and HumanMessage(question)
    # 2. Give back the text of the reply: reply.content
    return "say is not written yet"


# ======================================================================== step 2: prompt | model | parser
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM),
        ("human", "Explain the banking term {term} to {customer}."),
    ]
)
# ---- YOUR CODE: step 2, one line in place of the next line ----
# Join three parts with the pipe sign | : the prompt, then the model, then StrOutputParser()
chain = None


def explain(term, customer):
    return chain.invoke({"term": term, "customer": customer})


# ======================================================================== step 3: a function becomes a tool
@tool(parse_docstring=True)
def get_loan(customer_id: str) -> dict:
    """Look up one customer's loan in the bank's records: product, outstanding amount in rupees, EMI in rupees, EMI day of the month.

    Args:
        customer_id: The customer id, for example C1001
    """
    return bank_tools.get_loan(customer_id)


# ---- YOUR CODE: step 3, three small changes ----
# 1. Put the decorator on a line of its own above def emi:  @tool(parse_docstring=True)
# 2. Give every parameter its type in the def line: amount, annual_rate and years are float, and the function gives back a dict
# 3. Further down, add emi to the list TOOLS, after get_loan
def emi(amount, annual_rate, years):
    """Calculate the monthly EMI in rupees for a loan.

    Args:
        amount: The loan amount in rupees, for example 1000000 for 10 lakh
        annual_rate: The interest rate in percent per year, for example 9
        years: The length of the loan in years
    """
    return bank_tools.emi(amount, annual_rate, years)


@tool(parse_docstring=True)
def to_rupees(amount: float, currency: str) -> dict:
    """Convert an amount of foreign currency into rupees at the branch's rate of today.

    Args:
        amount: The amount in the foreign currency
        currency: The currency code in capital letters: USD, EUR or GBP
    """
    return bank_tools.to_rupees(amount, currency)


@tool(parse_docstring=True)
def open_application(name: str, amount: int) -> dict:
    """Open a new loan application at the branch. This creates a record. Use it only when the customer clearly asks to apply.

    Args:
        name: The full name of the customer
        amount: The loan amount in rupees, a whole number, for example 200000 for 2 lakh
    """
    return bank_tools.open_application(name, amount)


TOOLS = [get_loan, to_rupees, open_application]
BY_NAME = {one.name: one for one in TOOLS}  # the AVAILABLE of Session 20: from a name to the tool


# ======================================================================== step 4: the loop by hand, with LangChain's pieces
# ---- YOUR CODE: step 4, first place: one line in place of the next line ----
# Give the model the list of tools: llm.bind_tools(TOOLS)
llm_with_tools = None


def pick_model(rounds):
    """The choice() of Session 20b. Until the limit the model may ask for a tool; at the limit it must answer."""
    if rounds >= MAX_ROUNDS:
        print("LIMIT:", MAX_ROUNDS, "tool rounds used. The model must answer now.")
        return llm.bind_tools(TOOLS, tool_choice="none")
    return llm_with_tools


def run_tool(call, tools_used):
    """Run one request of the model and give back a ToolMessage. An error is a result too (Session 20)."""
    name = call["name"]
    seen_before = name in tools_used
    tools_used.append(name)
    if name not in BY_NAME:
        result = {"error": f"no tool {name}"}
    elif name in ONCE_PER_TURN and seen_before:
        result = {"error": f"{name} was already done in this turn"}
    else:
        try:
            return BY_NAME[name].invoke(call)  # LangChain checks the arguments, runs the function and builds the ToolMessage
        except Exception as problem:
            result = {"error": f"{name} failed: {problem}"}
    return ToolMessage(content=json.dumps(result), tool_call_id=call["id"])


def ask(question):
    """One turn with tools: the loop of Session 20b. Gives back the answer and the list of messages."""
    messages = [SystemMessage(SYSTEM), HumanMessage(question)]
    tools_used = []
    rounds = 0
    while True:
        # ---- YOUR CODE: step 4, second place: six lines in place of the next line ----
        # 1. Call the model:  ai = pick_model(rounds).invoke(messages)
        # 2. Add ai to messages (the whole object, as it is)
        # 3. If ai.tool_calls is empty, give back two things: ai.content and messages
        # 4. Otherwise, for every call in ai.tool_calls: add run_tool(call, tools_used) to messages
        return "ask is not written yet", messages
        rounds += 1


# ======================================================================== step 5: the loop in one line, and our two rules
# ---- YOUR CODE: step 5, second half: two lines between the square brackets ----
# 1. ModelCallLimitMiddleware(run_limit=MAX_ROUNDS + 1),                              at most five calls to the model in one turn
# 2. ToolCallLimitMiddleware(tool_name="open_application", run_limit=1),            the tool that writes: once in one turn
RULES = []

# ---- YOUR CODE: step 5, first half: one line in place of the next line ----
# Let LangChain build the loop: create_agent(...) with llm, TOOLS, system_prompt=SYSTEM and middleware=RULES
agent = None


def ask_agent(question):
    """The same turn, with LangChain's own loop. Gives back the answer and the list of messages."""
    result = agent.invoke({"messages": [HumanMessage(question)]})
    return result["messages"][-1].content, result["messages"]


# ======================================================================== try it (given; nothing to write below this line)
def show(messages):
    """Print a list of messages, one line each: the trace of a turn."""
    for message in messages:
        kind = type(message).__name__
        if isinstance(message, AIMessage) and message.tool_calls:
            for call in message.tool_calls:
                print(f"  {kind:<14} ASKS {call['name']} {call['args']}")
        else:
            print(f"  {kind:<14} {message.content}")


def not_yet(step, what):
    sys.exit(f"Step {step} is not written yet: {what}. Look for the marker YOUR CODE: step {step}.")


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "1"
    if llm is None:
        not_yet(1, "llm is still None")
    if step == "1":
        reply = llm.invoke("Say hello to the customers of Setu Bank in five words.")
        print(type(reply).__name__)
        print(reply.content)
        print(reply.usage_metadata)
        print(say("What is a fixed deposit?"))
    if step == "2":
        show(prompt.invoke({"term": "EMI", "customer": FARMER}).to_messages())
        if chain is None:
            not_yet(2, "chain is still None")
        print(explain("EMI", FARMER))
    if step == "3":
        if not hasattr(emi, "name"):
            not_yet(3, "emi is still a plain function, without the decorator")
        print(json.dumps(convert_to_openai_tool(emi), indent=2))
        print(emi.invoke({"amount": 1000000, "annual_rate": 9, "years": 5}))
        print("TOOLS:", [one.name for one in TOOLS])
    if step == "4":
        if llm_with_tools is None:
            not_yet(4, "llm_with_tools is still None")
        answer, messages = ask(DOLLARS)
        show(messages)
        print("ANSWER:", answer)
    if step == "5":
        if agent is None:
            not_yet(5, "agent is still None")
        answer, messages = ask_agent(DOLLARS)
        show(messages)
        print("ANSWER:", answer)
