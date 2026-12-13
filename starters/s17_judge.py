"""Session 17: an LLM judge. A second LLM call checks an answer against the bank's rules."""
# Starter for Session 17. From inside mywork:  copy ..\starters\s17_judge.py judge.py
# Everything is written for you except the middle of the function count_agree. Until you write it, the judge agrees on 0.

import os
import time
from pathlib import Path
from typing import Literal

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv(override=True)
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))
MODEL = os.getenv("MODEL")

JUDGE_FILE = Path(__file__).parent / "prompts" / "judge_v1.txt"
JUDGE = JUDGE_FILE.read_text(encoding="utf-8")
PAUSE = 4


class Verdict(BaseModel):
    why: str
    verdict: Literal["pass", "fail"]


def judge(text, category, urgency):
    question = f"<complaint>\n{text}\n</complaint>\n<answer>\ncategory: {category}\nurgency: {urgency}\n</answer>"
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": JUDGE}, {"role": "user", "content": question}],
        response_format={"type": "json_object"},
    )
    return Verdict.model_validate_json(reply.choices[0].message.content)


def count_agree(expected, verdicts):
    agree = 0
    for want, got in zip(expected, verdicts):
        # ---- YOUR CODE: step 5 of the class, two lines. Type them in place of the word pass. ----
        # If the person (want) and the judge (got) say the same, add 1 to agree
        pass
    return agree


if __name__ == "__main__":
    cases = pd.read_csv("judge_cases.csv").to_dict("records")
    expected = []
    verdicts = []
    for case in cases:
        result = judge(case["text"], case["category"], case["urgency"])
        expected.append(case["expected"])
        verdicts.append(result.verdict)
        mark = "ok  " if result.verdict == case["expected"] else "MISS"
        print(mark, case["id"], "a person says", case["expected"], "| the judge says", result.verdict, "|", result.why[:70])
        time.sleep(PAUSE)
    print(f"the judge agrees with the person on {count_agree(expected, verdicts)} of {len(cases)}")
