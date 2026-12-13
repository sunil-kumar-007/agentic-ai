r"""Session 20b practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s20b_practice.py mywork\s20b_practice.py
Work in mywork\s20b_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s20b_practice.py -k easy
    uv run pytest tests/test_s20b_practice.py -k medium
    uv run pytest tests/test_s20b_practice.py -k hard
    uv run pytest tests/test_s20b_practice.py            all: 6 passed

No LLM, no server and no key are needed: these are three small functions that work on the things
your loop produced in class. A trace is the list that POST /chat returned under "trace":
    [{"round": 1, "tool": "to_rupees", "arguments": "{\"amount\": 500, \"currency\": \"gbp\"}", "result": {"error": "no rate for gbp"}},
     {"round": 2, "tool": "to_rupees", "arguments": "{\"amount\": 500, \"currency\": \"GBP\"}", "result": {"currency": "GBP", "rate": 107.3, "rupees": 53650}}]
"arguments" is TEXT (the JSON the model wrote). "result" is a dict (what our function returned).
Look back at tool_loop and run_tool in mywork\chat_api.py.
"""
import json


# ---- EASY ------------------------------------------------------------------
# After a bad day somebody asks: in which rounds did a tool fail?
# Return the list of the round numbers whose result has the key "error", in the same order.
# A trace without errors, or an empty trace, gives an empty list.
#   failed_rounds(the trace above)   gives [1]
def failed_rounds(trace):
    pass


# ---- MEDIUM ----------------------------------------------------------------
# A model that goes in circles asks for the same tool with the same arguments again and again.
# Return True if two entries of the trace have the same tool AND the same arguments, otherwise False.
# "The same arguments" means the same VALUES: {"amount": 500, "currency": "GBP"} and {"currency":"GBP","amount":500}
# are the same request, although the two texts differ. So compare what json.loads gives, not the text.
# If the text of an entry is not JSON, compare the text itself.
#   hint: json.loads raises ValueError for text that is not JSON.
#   going_in_circles(the trace above)   gives False   (gbp and GBP are two different requests)
def going_in_circles(trace):
    pass


# ---- HARD ------------------------------------------------------------------
# In class we ran only the FIRST request of a message: message.tool_calls[0]. Some models send several requests
# in ONE message ("parallel tool calls"), and then every request needs its own tool message.
#   calls       the requests of one message, a list of dicts:  {"id": "call_1", "name": "emi", "arguments": "{...}"}
#   available   a dict: the name of a tool -> the function   (like AVAILABLE in chat_api.py)
# Return the list of tool messages, one per request, in the same order:
#   {"role": "tool", "tool_call_id": "call_1", "content": "<the result as JSON text>"}
# Rules for the result (the same as run_tool in class):
#   - the name is not in available          ->  {"error": "no tool <name>"}
#   - anything fails while running it       ->  {"error": "<name> failed: <the problem>"}
#   - otherwise                             ->  what the function returned
# One more rule, new: if the SAME id comes twice, run only the first one; for the second the result is
#   {"error": "duplicate request <id>"}
#   hint: json.dumps turns a dict into JSON text; **json.loads(text) opens the arguments.
def answer_all(calls, available):
    pass
