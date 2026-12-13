"""Session 21 practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s21_practice.py          all: 6 passed
    uv run pytest tests/test_s21_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s21_practice.py   (no LLM, no server and no key are needed)
First:  copy starters\\s21_practice.py mywork\\s21_practice.py
"""
import importlib.util
from pathlib import Path

import pytest
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.runnables import RunnableLambda
from langchain_core.utils.function_calling import convert_to_openai_tool

ROOT = Path(__file__).resolve().parent.parent


def asks(*requests):
    """An AIMessage in which the model asks for tools: asks(("emi", {...}), ...)"""
    calls = [{"name": name, "args": args, "id": f"call_{number}", "type": "tool_call"} for number, (name, args) in enumerate(requests, start=1)]
    return AIMessage(content="", tool_calls=calls)


DOLLARS = [
    SystemMessage("You are the assistant of Setu Bank."),
    HumanMessage("What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?"),
    asks(("to_rupees", {"amount": 20000, "currency": "USD"})),
    ToolMessage(content='{"currency": "USD", "rate": 84.5, "rupees": 1690000}', tool_call_id="call_1"),
    asks(("emi", {"amount": 1690000, "annual_rate": 9, "years": 5})),
    ToolMessage(content='{"emi": 35082}', tool_call_id="call_1"),
    AIMessage("The EMI would be 35,082 rupees a month."),
]


@pytest.fixture(scope="module")
def mine():
    path = ROOT / "mywork" / "s21_practice.py"
    if not path.exists():
        pytest.fail("mywork/s21_practice.py not found. Copy it first: "
                    "copy starters\\s21_practice.py mywork\\s21_practice.py")
    spec = importlib.util.spec_from_file_location("s21_practice", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pretend(reply, seen):
    """A pretend model for a chain: it keeps the messages it was given and answers with `reply`."""
    def answer(prompt_value):
        seen.extend(prompt_value.to_messages())
        return AIMessage(reply)
    return RunnableLambda(answer)


def test_easy_the_tools_in_the_order_they_were_asked_for(mine):
    assert mine.tools_asked(DOLLARS) == ["to_rupees", "emi"], "read message.tool_calls of every AIMessage, in order, and collect call[\"name\"]"
    assert mine.tools_asked(DOLLARS[:2] + DOLLARS[-1:]) == [], "a turn without tools gives an empty list (not None)"
    assert mine.tools_asked([]) == []


def test_easy_one_message_can_hold_several_requests(mine):
    turn = [HumanMessage("What do I owe, and what is 500 pounds in rupees?"),
            asks(("get_loan", {"customer_id": "C1001"}), ("to_rupees", {"amount": 500, "currency": "GBP"})),
            ToolMessage(content="{}", tool_call_id="call_1"), ToolMessage(content="{}", tool_call_id="call_2"),
            asks(("get_loan", {"customer_id": "C1001"})), ToolMessage(content="{}", tool_call_id="call_1"), AIMessage("Done.")]
    assert mine.tools_asked(turn) == ["get_loan", "to_rupees", "get_loan"], \
        "one AIMessage can hold two requests: go through all of message.tool_calls, and keep a name that comes twice"


def test_medium_fd_interest_is_a_tool_that_describes_itself(mine):
    fd_interest = mine.fd_interest
    assert hasattr(fd_interest, "invoke") and hasattr(fd_interest, "name"), "fd_interest is still a plain function: put @tool(parse_docstring=True) above it"
    described = convert_to_openai_tool(fd_interest)["function"]
    assert described["name"] == "fd_interest"
    assert len(described["description"].split()) >= 5, f"the first sentence of the docstring is what the model reads: at least five words; yours is {described['description']!r}"
    properties = described["parameters"]["properties"]
    assert [properties[name].get("type") for name in ("amount", "annual_rate", "years")] == ["number", "number", "integer"], \
        f"amount and annual_rate are float, years is int; the description for the model says {properties}"
    for name in ("amount", "annual_rate", "years"):
        assert properties[name].get("description"), f"the parameter {name} has no description: write one line for it under Args: in the docstring"


def test_medium_fd_interest_calculates_and_checks_its_arguments(mine):
    fd_interest = mine.fd_interest
    assert hasattr(fd_interest, "invoke"), "fd_interest is still a plain function: put @tool(parse_docstring=True) above it"
    assert fd_interest.invoke({"amount": 100000, "annual_rate": 7, "years": 3}) == {"interest": 21000}
    assert fd_interest.invoke({"amount": 250000, "annual_rate": 6.5, "years": 1}) == {"interest": 16250}, "round the interest to a whole rupee"
    with pytest.raises(Exception):
        fd_interest.invoke({"amount": 100000, "annual_rate": 7, "years": "three"})


def test_hard_the_chain_sends_the_complaint_and_gives_back_one_category(mine):
    seen = []
    answer = mine.classify(pretend("Card", seen), "My debit card was charged twice.")
    assert answer == "Card"
    assert [type(message).__name__ for message in seen] == ["SystemMessage", "HumanMessage"], \
        f"the prompt has a system and a human message; the model received {[type(message).__name__ for message in seen]}"
    assert all(word in seen[0].content for word in mine.CATEGORIES), "the system message should name the four categories"
    assert seen[1].content == "My debit card was charged twice.", f"the human message is the complaint, filled into {{complaint}}; the model received {seen[1].content!r}"


def test_hard_the_answer_of_the_model_is_cleaned_and_checked(mine):
    assert mine.classify(pretend(" loan.\n", []), "My EMI was taken twice.") == "Loan", 'clean the answer: " loan.\\n" becomes "Loan"'
    assert mine.classify(pretend("DIGITAL", []), "The app does not open.") == "Digital"
    assert mine.classify(pretend("I think this is about a card.", []), "x") == "Other", "a word that is not one of the four categories becomes Other"
