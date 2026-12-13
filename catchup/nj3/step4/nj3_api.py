# New-joiner catch-up 3 · the service · end of step 4: a form that checks itself
# Run from the adv-genai folder:  uv run python mywork\nj3_api.py
from pydantic import BaseModel, Field, ValidationError


class LoanForm(BaseModel):
    """The application form as it arrives from outside. Every box is checked."""
    name: str = Field(min_length=1)
    monthly_income: float = Field(gt=0)
    existing_emi: float = Field(ge=0)
    credit_score: int = Field(ge=300, le=900)
    requested_emi: float = Field(gt=0)
    amount: int = Field(gt=0)


if __name__ == "__main__":
    ravi = LoanForm(name="Ravi", monthly_income="80000", existing_emi=10000,
                    credit_score=720, requested_emi=15000, amount=500000)
    print(ravi)
    print(ravi.monthly_income + 1)
    try:
        zoya = LoanForm(name="Zoya", monthly_income=0, existing_emi=0,
                        credit_score=950, requested_emi=10000, amount=200000)
        print(zoya)
    except ValidationError as e:
        print(e)
    print(ravi.model_dump())
    text = ravi.model_dump_json()
    print(text)
    again = LoanForm.model_validate_json(text)
    print(again.name, again.credit_score)
