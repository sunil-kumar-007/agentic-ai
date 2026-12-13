"""Session 17: measure a prompt version on the golden set. Start the server first."""
# Starter for Session 17. From the adv-genai folder:  copy starters\s17_eval_prompt.py mywork\eval_prompt.py
# Everything is written for you except the middle of the function score. Until you write it, every count is 0.

import time
from pathlib import Path

import httpx
import pandas as pd

API = "http://127.0.0.1:8008"
CASES_FILE = "golden.csv"
PAUSE = 4  # seconds to wait between two complaints, so that we stay inside the provider's rate limit
LOG = Path("eval_log.csv")


def score(cases, answers):
    result = {"cases": len(cases), "category": 0, "urgency": 0, "both": 0, "errors": 0}
    for case, answer in zip(cases, answers):
        # ---- YOUR CODE: step 2 of the class, nine lines. Type them in place of the word pass. ----
        # 1. An error reply has no "category" key: add 1 to result["errors"], then  continue
        # 2. category_ok = is the answer's category equal to the case's category?
        #    urgency_ok  = the same for urgency (use answer.get("urgency"))
        # 3. Three separate ifs: add 1 to result["category"], to result["urgency"], to result["both"]
        pass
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
