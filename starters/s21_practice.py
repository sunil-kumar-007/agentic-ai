r"""Session 21 practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s21_practice.py mywork\s21_practice.py
Work in mywork\s21_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s21_practice.py -k easy
    uv run pytest tests/test_s21_practice.py -k medium
    uv run pytest tests/test_s21_practice.py -k hard
    uv run pytest tests/test_s21_practice.py            all: 6 passed

No LLM, no server and no key are needed. The three tasks use the pieces of LangChain you met in class:
the list of message objects of a turn, the decorator @tool, and the pipe.
Look back at show(), at the tool emi and at chain in mywork\lc_chat.py.
"""
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

CATEGORIES = ["Card", "Loan", "Account", "Digital"]


# ---- EASY ------------------------------------------------------------------
# ask() and ask_agent() give back the list of messages of a turn. That list is the trace of the turn.
# Return the names of the tools the model asked for, in the order in which it asked.
# The model's requests are in the AIMessage objects: message.tool_calls is a list of dicts with "name", "args" and "id".
# One AIMessage can hold several requests. A turn without tools, or an empty list, gives an empty list.
#   hint: isinstance(message, AIMessage) is True for the messages of the model.
#   tools_asked(the messages of the dollar question)   gives ["to_rupees", "emi"]
def tools_asked(messages):
    pass


# ---- MEDIUM ----------------------------------------------------------------
# Write a tool of your own. The bank pays simple interest on a fixed deposit:
#   interest = amount * annual_rate / 100 * years, rounded to a whole rupee.
# Change the function below into a LangChain tool, as you did with emi in class:
#   1. the decorator @tool(parse_docstring=True)
#   2. types in the def line: amount is float, annual_rate is float, years is int, and it gives back a dict
#   3. a docstring: one sentence that says what the tool does (at least five words: the model chooses a tool by reading it),
#      an empty line, then  Args:  and one line for each parameter, as in the docstring of emi
#   4. the body: give back {"interest": ...}
#   fd_interest.invoke({"amount": 100000, "annual_rate": 7, "years": 3})   gives {"interest": 21000}
def fd_interest(amount, annual_rate, years):
    pass


# ---- HARD ------------------------------------------------------------------
# The classifier of Session 13, as a chain. Write classify(llm, complaint):
#   1. Build a ChatPromptTemplate with two messages:
#        system:  one sentence that tells the model to answer with exactly one word out of Card, Loan, Account, Digital
#        human:   the complaint, as the blank {complaint}
#   2. Build the chain: the prompt, then llm, then StrOutputParser()
#   3. Run it with .invoke({"complaint": complaint})
#   4. Clean the answer: take away spaces and line breaks at both ends and a full stop at the end, and write it
#      with a capital first letter and small letters after it ("card.\n" becomes "Card").
#      If the cleaned word is not in CATEGORIES, give back "Other". A model's text is never trusted as it comes (Session 13).
# llm is given to your function, so that the test can hand in a pretend model. In your own code you would pass
# the llm of lc_chat.py.
def classify(llm, complaint):
    pass
