# Starter for Session 20b. From the adv-genai folder:  copy starters\s20b_bank_tools.py mywork\bank_tools.py
# It is the bank_tools.py of Session 20 with two tools that call your branch API. open_application is complete.
# Look for YOUR CODE in to_rupees: step 1.
"""Session 20: the bank's own records and calculations. Plain Python: there is no LLM in this file.
Session 20b: two tools ask our own branch service over HTTP."""

import httpx

BRANCH = "http://127.0.0.1:8008"

LOANS = {
    "C1001": {"customer": "Kavya Reddy", "product": "home loan", "outstanding": 2940000, "emi": 27800, "emi_day": 5},
    "C1002": {"customer": "Arjun Mehta", "product": "car loan", "outstanding": 410000, "emi": 12400, "emi_day": 10},
    "C1003": {"customer": "Fatima Sheikh", "product": "personal loan", "outstanding": 85000, "emi": 4300, "emi_day": 15},
}


def get_loan(customer_id):
    if customer_id not in LOANS:
        return {"error": f"no customer {customer_id}"}
    return LOANS[customer_id]


def emi(amount, annual_rate, years):
    monthly_rate = annual_rate / 12 / 100
    months = years * 12
    growth = (1 + monthly_rate) ** months
    return {"emi": round(amount * monthly_rate * growth / (growth - 1))}


def to_rupees(amount, currency):
    try:
        response = httpx.get(f"{BRANCH}/rates/{currency}", timeout=5)
    except httpx.ConnectError:
        return {"error": "the branch service is not answering"}
    # ---- YOUR CODE: step 1, four lines in place of the last line of this function ----
    # 1. If the status code is not 200, give back {"error": ...} with the branch's own sentence: response.json()["detail"]
    # 2. Otherwise take the rate out of response.json() and give back a dict with "currency", "rate" and "rupees"
    #    (rupees is amount times rate, rounded to a whole rupee)
    return {"error": "to_rupees is not written yet"}


def open_application(name, amount):
    try:
        response = httpx.post(f"{BRANCH}/applications", json={"name": name, "amount": amount}, timeout=5)
    except httpx.ConnectError:
        return {"error": "the branch service is not answering"}
    if response.status_code != 201:
        return {"error": f"the branch refused the application ({response.status_code})"}
    return response.json()


if __name__ == "__main__":
    print(get_loan("C1001"))
    print(get_loan("C9999"))
    print(emi(1000000, 9, 5))
    print(to_rupees(20000, "USD"))
    print(to_rupees(20000, "XYZ"))
