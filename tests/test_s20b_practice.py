"""Session 20b practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s20b_practice.py          all: 6 passed
    uv run pytest tests/test_s20b_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s20b_practice.py   (no LLM, no server and no key are needed)
First:  copy starters\\s20b_practice.py mywork\\s20b_practice.py
"""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

POUNDS = [
    {"round": 1, "tool": "to_rupees", "arguments": '{"amount": 500, "currency": "gbp"}', "result": {"error": "no rate for gbp"}},
    {"round": 2, "tool": "to_rupees", "arguments": '{"amount": 500, "currency": "GBP"}', "result": {"currency": "GBP", "rate": 107.3, "rupees": 53650}},
]
STUCK = [
    {"round": 1, "tool": "get_loan", "arguments": '{"customer_id": "C1001"}', "result": {"customer": "Kavya Reddy"}},
    {"round": 2, "tool": "emi", "arguments": '{"amount": 100000, "annual_rate": 0, "years": 1}', "result": {"error": "emi failed: float division by zero"}},
    {"round": 3, "tool": "get_loan", "arguments": '{"customer_id":"C1001"}', "result": {"customer": "Kavya Reddy"}},
    {"round": 4, "tool": "get_loan", "arguments": '{"customer_id": "C9999"}', "result": {"error": "no customer C9999"}},
]


@pytest.fixture(scope="module")
def mine():
    path = ROOT / "mywork" / "s20b_practice.py"
    if not path.exists():
        pytest.fail("mywork/s20b_practice.py not found. Copy it first: "
                    "copy starters\\s20b_practice.py mywork\\s20b_practice.py")
    spec = importlib.util.spec_from_file_location("s20b_practice", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_easy_the_rounds_that_failed(mine):
    assert mine.failed_rounds(POUNDS) == [1], "round 1 has an error in its result, round 2 has none"
    assert mine.failed_rounds(STUCK) == [2, 4], "return the round numbers in the order of the trace"


def test_easy_no_errors_no_rounds(mine):
    assert mine.failed_rounds([]) == [], "an empty trace gives an empty list (not None)"
    assert mine.failed_rounds(POUNDS[1:]) == [], "a trace without errors gives an empty list"


def test_medium_the_same_request_twice(mine):
    assert mine.going_in_circles(STUCK) is True, \
        'rounds 1 and 3 are the same request: get_loan for C1001. The two texts differ by one space, so compare json.loads(...) of them'
    assert mine.going_in_circles(POUNDS) is False, "gbp and GBP are two different requests"
    assert mine.going_in_circles([]) is False


def test_medium_same_arguments_other_tool_and_text_that_is_not_json(mine):
    two_tools = [{"round": 1, "tool": "get_loan", "arguments": '{"customer_id": "C1001"}', "result": {}},
                 {"round": 2, "tool": "close_account", "arguments": '{"customer_id": "C1001"}', "result": {"error": "no tool close_account"}}]
    assert mine.going_in_circles(two_tools) is False, "the same arguments for two different tools is not a circle"
    reordered = [{"round": 1, "tool": "to_rupees", "arguments": '{"amount": 500, "currency": "GBP"}', "result": {}},
                 {"round": 2, "tool": "to_rupees", "arguments": '{"currency":"GBP","amount":500}', "result": {}}]
    assert mine.going_in_circles(reordered) is True, "the same values in another order are the same request"
    broken = [{"round": 1, "tool": "get_loan", "arguments": '{"customer_id": C1001', "result": {"error": "x"}},
              {"round": 2, "tool": "get_loan", "arguments": '{"customer_id": C1001', "result": {"error": "x"}}]
    assert mine.going_in_circles(broken) is True, "text that is not JSON: compare the text itself"


def double(number):
    return {"double": number * 2}


def test_hard_one_tool_message_per_request_in_order(mine):
    calls = [{"id": "call_1", "name": "double", "arguments": '{"number": 4}'},
             {"id": "call_2", "name": "double", "arguments": '{"number": 10}'}]
    answers = mine.answer_all(calls, {"double": double})
    assert [a["role"] for a in answers] == ["tool", "tool"] and [a["tool_call_id"] for a in answers] == ["call_1", "call_2"], f"got: {answers}"
    assert all(isinstance(a["content"], str) for a in answers), "content is JSON TEXT: use json.dumps"
    assert [json.loads(a["content"]) for a in answers] == [{"double": 8}, {"double": 20}]
    assert mine.answer_all([], {"double": double}) == []


def test_hard_errors_and_a_duplicate_id(mine):
    ran = []

    def record(number):
        ran.append(number)
        return {"double": number * 2}

    calls = [{"id": "call_1", "name": "close_account", "arguments": "{}"},
             {"id": "call_2", "name": "double", "arguments": '{"number": 4'},
             {"id": "call_3", "name": "double", "arguments": '{"number": 7}'},
             {"id": "call_3", "name": "double", "arguments": '{"number": 7}'},
             {"id": "call_4", "name": "double", "arguments": '{"amount": 7}'}]
    results = [json.loads(a["content"]) for a in mine.answer_all(calls, {"double": record})]
    assert results[0] == {"error": "no tool close_account"}
    assert results[1]["error"].startswith("double failed: "), f"broken arguments: an error that starts with 'double failed: '; got {results[1]}"
    assert results[2] == {"double": 14}
    assert results[3] == {"error": "duplicate request call_3"}, "the same id a second time is not run again"
    assert results[4]["error"].startswith("double failed: "), "a wrong argument name: an error, not a crash"
    assert ran == [7], f"the function should have run exactly once, with 7; it ran with {ran}"
