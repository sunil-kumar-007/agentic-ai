"""Sessions 17 and 18: measure a prompt version on a file of labelled cases. Start the server first."""
# Given complete for Session 18. From the adv-genai folder:  copy starters\s18_eval_prompt.py mywork\eval_prompt.py
# It is the script of Session 17 with one change: the file of cases can be named on the command line.

import sys
import time
from pathlib import Path

import httpx
import pandas as pd

API = "http://127.0.0.1:8008"
CASES_FILE = sys.argv[1] if len(sys.argv) > 1 else "golden.csv"
PAUSE = 4  # seconds to wait between two complaints, so that we stay inside the provider's rate limit
LOG = Path("eval_log.csv")


def score(cases, answers):
    result = {"cases": len(cases), "category": 0, "urgency": 0, "both": 0, "errors": 0}
    for case, answer in zip(cases, answers):
        if "category" not in answer:
            result["errors"] += 1
            continue
        category_ok = answer["category"] == case["category"]
        urgency_ok = answer.get("urgency") == case["urgency"]
        if category_ok:
            result["category"] += 1
        if urgency_ok:
            result["urgency"] += 1
        if category_ok and urgency_ok:
            result["both"] += 1
    return result


def percent(part, whole):
    return round(100 * part / whole, 1)


if __name__ == "__main__":
    prompt_file = httpx.get(f"{API}/prompt").json()["file"]
    cases = pd.read_csv(CASES_FILE).to_dict("records")
    answers = []
    seconds = 0
    for case in cases:
        start = time.perf_counter()
        answer = httpx.post(f"{API}/classify", json={"text": case["text"]}, timeout=60).json()
        seconds += time.perf_counter() - start
        answers.append(answer)
        if score([case], [answer])["both"] == 0:
            print("MISS", case["id"], case["category"], case["urgency"], "->", answer.get("category"), answer.get("urgency"), "|", case["text"][:50])
        time.sleep(PAUSE)
    result = score(cases, answers)
    n = result["cases"]
    print(f"prompt   {prompt_file} on {CASES_FILE}")
    print(f"category {result['category']} of {n} ({percent(result['category'], n)}%)")
    print(f"urgency  {result['urgency']} of {n} ({percent(result['urgency'], n)}%)")
    print(f"both     {result['both']} of {n} ({percent(result['both'], n)}%)")
    print(f"errors   {result['errors']}")
    result["prompt"] = prompt_file
    result["cases_file"] = CASES_FILE
    result["seconds_each"] = round(seconds / n, 2)
    pd.DataFrame([result]).to_csv(LOG, mode="a", header=not LOG.exists(), index=False)
    print(f"{result['seconds_each']} seconds for one complaint. Saved in {LOG}")
