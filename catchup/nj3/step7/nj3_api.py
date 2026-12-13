# New-joiner catch-up 3 · the service · end of step 7: an async endpoint that calls the head office
# Run from inside mywork:  uv run uvicorn nj3_api:app --reload --port 8011
# Then open http://127.0.0.1:8011/docs
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from nj2_counter import Applicant, decide

HEAD_OFFICE = "http://127.0.0.1:8006"
KEY = "demo-key"
PRODUCTS = {"home": 8.5, "car": 9.5, "personal": 12.0}


class LoanForm(BaseModel):
    """The application form as it arrives from outside. Every box is checked."""
    name: str = Field(min_length=1)
    monthly_income: float = Field(gt=0)
    existing_emi: float = Field(ge=0)
    credit_score: int = Field(ge=300, le=900)
    requested_emi: float = Field(gt=0)
    amount: int = Field(gt=0)


def to_applicant(form):
    """The checked form becomes the Applicant that our rule from catch-up 2 understands."""
    return Applicant(form.name, form.monthly_income, form.existing_emi,
                     form.credit_score, form.requested_emi)


app = FastAPI(title="Setu Bank Loan Counter")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products/{name}")
def get_product(name: str):
    if name not in PRODUCTS:
        raise HTTPException(status_code=404, detail=f"no product called {name}")
    return {"product": name, "rate": PRODUCTS[name]}


@app.post("/decide")
def decide_loan(form: LoanForm):
    applicant = to_applicant(form)
    return {"name": form.name, "foir": round(applicant.foir(), 2), "decision": decide(applicant)}


@app.post("/apply")
async def apply(form: LoanForm):
    decision = decide(to_applicant(form))
    if decision != "approved":
        return {"name": form.name, "decision": decision, "head_office_id": None}
    headers = {"Authorization": f"Bearer {KEY}"}
    body = {"name": form.name, "amount": form.amount}
    try:
        async with httpx.AsyncClient(base_url=HEAD_OFFICE, headers=headers) as client:
            response = await client.post("/applications", json=body)
    except httpx.ConnectError:
        raise HTTPException(status_code=502, detail="the head office is not answering")
    response.raise_for_status()
    return {"name": form.name, "decision": decision, "head_office_id": response.json()["id"]}
