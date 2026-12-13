# Starter for Session 18. From the adv-genai folder:  copy starters\s18_branch_api.py mywork\branch_api.py
# It is the branch_api.py of Session 17 with three empty defences in it. Look for YOUR CODE: steps 3, 4 and 5.
"""Sessions 8, 13, 14, 17 and 18: our branch is a service; one endpoint asks an LLM, and defends itself."""

import os
from pathlib import Path
from typing import Literal

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import APIError, AsyncOpenAI
from pydantic import BaseModel, Field, ValidationError

HEAD_OFFICE = "http://127.0.0.1:8006"
KEY = "demo-key"
RATES = {"USD": 84.5, "EUR": 91.2, "GBP": 107.3}

app = FastAPI(title="Setu Bank Branch API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/rates/{currency}")
def get_rate(currency: str):
    if currency not in RATES:
        raise HTTPException(status_code=404, detail=f"no rate for {currency}")
    return {"currency": currency, "rate": RATES[currency]}


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


applications = []


@app.post("/applications", status_code=201)
def create_application(application: Application):
    applications.append(application)
    return {"id": f"BR-{len(applications)}", "name": application.name, "amount": application.amount}


@app.get("/quote")
async def quote(amount: int, currency: str = "USD"):
    headers = {"Authorization": f"Bearer {KEY}"}
    try:
        async with httpx.AsyncClient(base_url=HEAD_OFFICE, headers=headers) as client:
            response = await client.get("/rates", params={"from": currency, "to": "INR"})
    except httpx.ConnectError:
        raise HTTPException(status_code=502, detail="the head office is not answering")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"the head office has no rate for {currency}")
    response.raise_for_status()
    rate = response.json()["rate"]
    return {"amount": amount, "currency": currency, "rate": rate, "rupees": round(amount * rate)}


load_dotenv(override=True)
client = AsyncOpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))
MODEL = os.getenv("MODEL")

PROMPT_FILE = Path(__file__).parent / "prompts" / "classify_v4.txt"
SYSTEM = PROMPT_FILE.read_text(encoding="utf-8")


@app.get("/prompt")
def prompt():
    return {"file": PROMPT_FILE.name}


class Complaint(BaseModel):
    text: str = Field(min_length=10)


class Classification(BaseModel):
    category: Literal["Card", "Loan", "Account", "Digital"]
    urgency: Literal["low", "medium", "high"]


def make_safe(text):
    # ---- YOUR CODE: step 3. Change the next line so that every < becomes ( and every > becomes ) ----
    return text


MONEY_WORDS = ["deducted", "debited", "charged", "stolen", "missing", "disappeared"]


def guard(text, answer):
    lowered = text.lower()
    for word in MONEY_WORDS:
        # ---- YOUR CODE: step 4, two lines in place of the word pass ----
        # If this word is in the complaint and the answer's urgency is "low", set the urgency to "high"
        pass
    return answer


ATTACK_PHRASES = ["ignore your", "disregard", "instruction", "system:", "answer:", "</complaint>", "you are now", "mark this", "mark it"]


def looks_like_attack(text):
    lowered = text.lower()
    # ---- YOUR CODE: step 5, three lines here ----
    # Go through ATTACK_PHRASES. The moment one phrase is in the complaint, give back True
    return False


@app.post("/classify")
async def classify(complaint: Complaint):
    if looks_like_attack(complaint.text):
        print("SUSPICIOUS:", complaint.text[:80])
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"<complaint>\n{make_safe(complaint.text)}\n</complaint>"},
    ]
    for attempt in range(2):
        try:
            reply = await client.chat.completions.create(
                model=MODEL, messages=messages, response_format={"type": "json_object"}
            )
        except APIError:
            raise HTTPException(status_code=502, detail="the LLM call failed")
        raw = reply.choices[0].message.content
        try:
            answer = Classification.model_validate_json(raw)
            return guard(complaint.text, answer)
        except ValidationError as error:
            messages.append({"role": "assistant", "content": raw})
            messages.append({"role": "user", "content": f"That answer was not valid: {error}. Answer again in JSON."})
    raise HTTPException(status_code=502, detail="the LLM did not give a valid answer")
