# New-joiner catch-up 3 · the client · end of step 2: a GET request
# Run from the adv-genai folder:  uv run python mywork\nj3_client.py
# The head office must be running in a second terminal:  uv run python tools\head_office.py
import json

import httpx

BASE_URL = "http://127.0.0.1:8006"
KEY = "demo-key"


def read_id(text):
    """The head office answers in JSON text. Give back the id it holds."""
    data = json.loads(text)
    return data["id"]


def get_rate(currency):
    """Ask the head office what one unit of a currency costs in rupees."""
    headers = {"Authorization": f"Bearer {KEY}"}
    params = {"from": currency, "to": "INR"}
    response = httpx.get(f"{BASE_URL}/rates", params=params, headers=headers)
    response.raise_for_status()
    return response.json()["rate"]


if __name__ == "__main__":
    form = {"name": "Ravi", "amount": 500000, "salaried": True, "co_applicant": None}
    text = json.dumps(form)
    print(text)
    print(type(form), type(text))
    back = json.loads(text)
    print(back["amount"] + 1)
    print(read_id('{"id": "APP-1001", "name": "Ravi", "amount": 500000, "status": "received"}'))
    print("1 USD =", get_rate("USD"), "INR")
