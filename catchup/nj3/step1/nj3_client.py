# New-joiner catch-up 3 · the client · end of step 1: JSON
# Run from the adv-genai folder:  uv run python mywork\nj3_client.py
import json


def read_id(text):
    """The head office answers in JSON text. Give back the id it holds."""
    data = json.loads(text)
    return data["id"]


if __name__ == "__main__":
    form = {"name": "Ravi", "amount": 500000, "salaried": True, "co_applicant": None}
    text = json.dumps(form)
    print(text)
    print(type(form), type(text))
    back = json.loads(text)
    print(back["amount"] + 1)
    print(read_id('{"id": "APP-1001", "name": "Ravi", "amount": 500000, "status": "received"}'))
