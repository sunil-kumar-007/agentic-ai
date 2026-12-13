# Advanced Agentic AI & AI Agents with Generative AI — course repository

This repository is the single source of truth for the course: every command shown in class is here, character for character. If a slide and this README disagree, the README wins.

**Rule for the whole course: every Python command starts with `uv run`.** Never plain `python`, never `conda`. Have Anaconda? Keep it — it is never used and never touched. See `(base)` in your prompt? Ignore it.

**Start every session with `git pull` in this folder.**

---

## Session 9a — set up your machine (Windows, PowerShell)

Already have Git, VS Code or Python? Keep them: run the version check only and skip the install line. Everyone runs steps 2 and 4–8.

| # | Step | Command |
|---|---|---|
| 1 | Git — verify; install only if missing, then **close and reopen the terminal** | `git --version` · `winget install --id Git.Git -e` |
| 2 | Clone this repo into Documents — never into `C:\WINDOWS\system32` | `cd ~\Documents` · `git clone https://github.com/byruajit/adv-genai.git` · `cd adv-genai` · `code .` |
| 3 | uv — one line, then **close and reopen the terminal** (have uv? `uv self update`) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` then `uv self version` |
| 3b | Only if step 3 still says "not recognized" after reopening | `[Environment]::SetEnvironmentVariable('Path', $env:Path + ';' + $HOME + '\.local\bin', 'User')` → reopen |
| 4 | Python 3.12 via uv — everyone, even with Python or Anaconda installed | `uv python install 3.12` then `uv python list` |
| 5 | Install the pinned packages (VS Code terminal: Ctrl+`) | `uv sync` |
| 6 | Private config — paste **your own** Groq key as `API_KEY` (free: console.groq.com → API Keys → Create); do not touch `MODEL`; no quotes; no trailing space | `copy .env.example .env` · `notepad .env` |
| 7 | First LLM call — read the token line | `uv run python hello.py` |
| 8 | **Checkpoint** — show the lab assistant | `uv run pytest tests/test_setup.py` → `3 passed` |
| 9 | At home tonight | ollama.com → install → `ollama pull llama3.2:3b` (about 2 GB) |

Then open today's notebook: `uv run jupyter lab module01/s09a_first_call.ipynb` (it runs without a key; model cells print `skipped` until `.env` is right). Its own check: `uv run pytest tests/test_s09a.py` → `6 passed`.

### Mac / Linux differences
Step 1: `xcode-select --install` (Mac) or `sudo apt install git` (Ubuntu) · VS Code from code.visualstudio.com, then Command Palette → "Shell Command: Install code command in PATH" · Step 3: `curl -LsSf https://astral.sh/uv/install.sh | sh` · Step 6: `cp .env.example .env`. Everything else is identical.

### Switching to Ollama (rate limits, or private data)
In `.env`, put `#` in front of the three Groq lines and remove `#` from the three Ollama lines. No code changes. Switch back the same way.

---

## Session 9b — How LLMs work: tokens, cost, the context window, embeddings

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder, VS Code terminal) | `git pull` · `uv sync` |
| 2 | Optional, for the embeddings section (Ollama running) | `ollama pull nomic-embed-text` (about 270 MB) — without it the notebook uses the cached vectors in the repo |
| 3 | Pre-read (10 minutes) | `module01/reading_tokens.md` |
| 4 | Lab | `uv run jupyter lab module01/s09b_tokens.ipynb` |
| 5 | **Checkpoint** | `uv run pytest tests/test_s09b.py -rs` → `5 passed` (a skipped test is not a pass: `-rs` says why) |

The first time the notebook counts tokens, `tiktoken` downloads its dictionary file (about 3 MB) once; after that it works offline.

---

## Session 3 — Python essentials I: clean and mask a customer message

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter into your work repository | `copy starters\s03_clean_text.py mywork\clean_text.py` |
| 3 | Fill in the six function bodies in `mywork\clean_text.py` — Copilot off, names unchanged | `code mywork\clean_text.py` |
| 4 | **Checkpoint** (from the `adv-genai` folder) | `uv run pytest tests/test_s03.py` → `8 passed` |
| 5 | See it work, then save your work | `uv run python mywork\clean_text.py` · in `mywork`: `git add clean_text.py` · `git commit -m "Add text cleaning and masking"` · `git push` |

Mac / Linux: `cp starters/s03_clean_text.py mywork/clean_text.py`.

---

## Session 4 — Python essentials II: three customers at a loan counter

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter into your work repository | `copy starters\s04_loan_rules.py mywork\loan_rules.py` |
| 3 | Do the four builds in `mywork\loan_rules.py` — Copilot off, names unchanged. Stuck for two minutes? Read one hint in `starters\s04_hints.md` | `code mywork\loan_rules.py` |
| 4 | Check one build at a time (from the `adv-genai` folder) | `uv run pytest tests/test_s04.py -k build1` (then `build2`, `build3`, `build4`) |
| 5 | **Checkpoint**: everything | `uv run pytest tests/test_s04.py` → `8 passed` |
| 6 | See it work, then save your work | `uv run python mywork\loan_rules.py` · in `mywork`: `git add loan_rules.py` · `git commit -m "Add loan eligibility rules"` · `git push` |

Mac / Linux: `cp starters/s04_loan_rules.py mywork/loan_rules.py`.

**Practice after class** (three short exercises, easy to hard, each with its own test): `copy starters\s04_practice.py mywork\s04_practice.py`, then `uv run pytest tests/test_s04_practice.py -k easy` (then `medium`, `hard`).

---

## Session 4b — From functions to objects: Student, Classroom, BankAccount

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Warm-up file, typed with the instructor (functions, then three students without a class) | `code mywork\warmup.py` · run after each step: `uv run python mywork\warmup.py` |
| 3 | The College classes, typed with the instructor — Copilot off | `code mywork\college.py` · `uv run python mywork\college.py` |
| 4 | **Check** the College code | `uv run pytest tests/test_s04b.py -k college` → `3 passed` |
| 5 | Your turn: copy the BankAccount starter, then do the four builds. Stuck for two minutes? Read one hint in `starters\s04b_hints.md` | `copy starters\s04b_bank.py mywork\bank.py` · `code mywork\bank.py` |
| 6 | Check one build at a time | `uv run pytest tests/test_s04b.py -k build1` (then `build2`, `build3`, `build4`) |
| 7 | **Checkpoint**: everything | `uv run pytest tests/test_s04b.py` → `9 passed` |
| 8 | See it work, then save your work (from inside `mywork`) | `uv run python mywork\bank.py` · `cd mywork` · `git add warmup.py college.py bank.py` · `git commit -m "Add functions warm-up, Student and BankAccount classes"` · `git push` |

Mac / Linux: `cp starters/s04b_bank.py mywork/bank.py`, and `/` instead of `\` in paths.

**Practice after class** (calculator, Employee, Course — easy to hard, each with its own test): `copy starters\s04b_practice.py mywork\s04b_practice.py`, then `uv run pytest tests/test_s04b_practice.py -k easy` (then `medium`, `hard`).

---

## Session 5 — Classes and project structure: the loanapp package

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter **folder** into your work repository | `Copy-Item -Recurse starters\s05_loanapp mywork\loanapp` |
| 3 | Fill in the bodies in `mywork\loanapp` (`__init__.py`, `products.py`, `config.py`) — Copilot off, names unchanged | `code mywork\loanapp` |
| 4 | **Checkpoint** (from the `adv-genai` folder) | `uv run pytest tests/test_s05.py` → `10 passed` |
| 5 | See it work, then save your work (both from inside `mywork`) | `uv run python -m loanapp.demo` · `git add loanapp` · `git commit -m "Add loanapp package"` · `git push` |

Mac / Linux: `cp -r starters/s05_loanapp mywork/loanapp`. Run step 2 once only: a second run puts the folder inside the first copy.

---

## Session 6 — JSON, HTTP and REST: our branch calls the head office

No starter file today: you build `mywork\head_office_client.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\head_office_client.py` |
| 3 | In a **second terminal**, start the practice head office and leave it running | `uv run python tools\head_office.py` |
| 4 | After each step, run your file | `uv run python mywork\head_office_client.py` |
| 5 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s06\step3.py mywork\head_office_client.py` (step1 to step5) |
| 6 | **Checkpoint** after step 5 (one step only: add `-k step3`) | `uv run pytest tests/test_s06.py` → `8 passed` |
| 7 | Save your work (inside `mywork`) | `git add head_office_client.py` · `git commit -m "Talk to the head office over HTTP"` · `git push` |

Mac / Linux: `cp catchup/s06/step3.py mywork/head_office_client.py`, and `/` instead of `\` in paths.

**An LLM call with no SDK** (uses your own `.env`): `uv run python starters\s06_raw_llm_call.py`.

**Practice after class** (status codes, a converter, pagination — easy to hard, each with its own test): `copy starters\s06_practice.py mywork\s06_practice.py`, then `uv run pytest tests/test_s06_practice.py -k easy` (then `medium`, `hard`).

---

## Session 7 — Async and Pydantic: check at the door, then ask together

No starter file today: you build `mywork\async_branch.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\async_branch.py` |
| 3 | In a **second terminal**, start the head office in **slow mode** and leave it running (stop last week's copy first with Ctrl+C) | `uv run python tools\head_office.py --slow 1` |
| 4 | After each step, run your file | `uv run python mywork\async_branch.py` |
| 5 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s07\step3.py mywork\async_branch.py` (step1 to step5) |
| 6 | **Checkpoint** after step 5 (one step only: add `-k step4`) | `uv run pytest tests/test_s07.py` → `8 passed` |
| 7 | Save your work (inside `mywork`) | `git add async_branch.py` · `git commit -m "Check applications and ask together"` · `git push` |

Mac / Linux: `cp catchup/s07/step3.py mywork/async_branch.py`, and `/` instead of `\` in paths.

**A prompt that allows `await`** (used in class): `uv run python -m asyncio`.

**Async with a real LLM** (uses your own `.env`; run it once, not in a loop): `uv run python starters\s07_llm_together.py`.

**Practice after class** (a Customer model, counting valid rows, fetching pages together — easy to hard): `copy starters\s07_practice.py mywork\s07_practice.py`, then `uv run pytest tests/test_s07_practice.py -k easy` (then `medium`, `hard`).

---

## Session 8 — APIs, Starlette and FastAPI: our branch becomes a service

No starter file today: you build `mywork\branch_api.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files and install FastAPI (in the `adv-genai` folder) | `git pull` then `uv sync` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\branch_api.py` |
| 3 | **Terminal A:** start the head office (normal speed) and leave it running | `uv run python tools\head_office.py` |
| 4 | **Terminal B:** from step 1 on, run your own server from inside `mywork` | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 5 | After each step: save, then try it in the browser | `http://127.0.0.1:8008/docs` |
| 6 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s08\step3.py mywork\branch_api.py` (step1 to step5) |
| 7 | **Checkpoint** after step 5, in `adv-genai` (one step only: add `-k step3`) | `uv run pytest tests/test_s08.py` → `9 passed` |
| 8 | Save your work (inside `mywork`) | `git add branch_api.py` · `git commit -m "Branch API with FastAPI"` · `git push` |

Mac / Linux: `cp catchup/s08/step3.py mywork/branch_api.py`, and `/` instead of `\` in paths. If Windows asks whether Python may use the network, click **Allow**. Port busy? Use `--port 8010`.

**Starlette demo** (shown in class; run it yourself afterwards, from `adv-genai`): `uv run uvicorn s08_starlette_demo:app --app-dir starters --port 8007`, then open `http://127.0.0.1:8007/health`, `/rates/USD`, `/rates/XYZ` and `/docs` (Starlette alone has no docs page: 404). Read `starters\s08_starlette_demo.py` next to your own `branch_api.py`.

**Practice after class** (three small endpoints, easy to hard): `copy starters\s08_practice.py mywork\s08_practice.py`, then `uv run pytest tests/test_s08_practice.py -k easy` (then `medium`, `hard`).

---

## Session 13 — Structured output: our API asks an LLM

You continue in the file from Session 8, `mywork\branch_api.py`, and add one endpoint, `POST /classify`, in five steps. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Check that your key still works | `uv run python hello.py` |
| 3 | No `branch_api.py` from Session 8? Take the finished one | `copy catchup\s13\step0.py mywork\branch_api.py` |
| 4 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 5 | Try each step in the browser | `http://127.0.0.1:8008/docs` → POST /classify |
| 6 | After step 4: watch a repair happen (uses a pretend LLM, nothing is sent to the internet) | `uv run python starters\s13_repair_demo.py` |
| 7 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s13\step3.py mywork\branch_api.py` (step1 to step5) |
| 8 | **Checkpoint** after step 5, in `adv-genai` (one step only: add `-k step3`) | `uv run pytest tests/test_s13.py` → `9 passed` |
| 9 | Save your work | `cd mywork`, `git add branch_api.py`, `git commit -m "Add /classify with structured output"`, `git push`, `cd ..` |

The tests use a pretend LLM, so they need no internet and cost nothing. Your key stays in `.env`: never in code, in chat or on a shared screen. The head office is not needed in this session.

**Practice after class** (a mood endpoint, easy to hard): `copy starters\s13_practice.py mywork\s13_practice.py`, then `uv run pytest tests/test_s13_practice.py -k easy` (then `medium`, `hard`).


---

## Session 8b — An agent behind your API (a first taste of agents, taught after Session 13)

This class has its own folder and its own environment, so that nothing you have built so far changes. **Do steps 1 to 3 the day before**: step 3 downloads about 650 MB.

| # | Step | Command |
|---|---|---|
| 1 | Get the files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the lab folder into your own folder (PowerShell) | `Copy-Item -Recurse labs\s08b_agent_preview mywork\agent_preview` |
| 3 | Go into it and install (several minutes) | `cd mywork\agent_preview` then `uv sync` |
| 4 | Check the install | `uv run python -c "import crewai; print(crewai.__version__)"` |
| 5 | In class: create your empty file | `code crew_api.py` |
| 6 | Steps 1 to 3: run the crew from the terminal | `uv run python crew_api.py` |
| 7 | After step 3: see exactly what the crew sends to the LLM (pretend LLM, nothing leaves your computer) | `uv run python peek_inside.py` |
| 8 | Step 4: start the API, then open `http://127.0.0.1:8010/docs` | `uv run uvicorn crew_api:app --reload --port 8010` |
| 9 | Fell behind? | `copy catchup\step2.py crew_api.py` (step1 to step4) |
| 10 | **Checkpoint** | `uv run pytest` → `7 passed` |
| 11 | Save your work (inside `mywork\agent_preview`) | `git add crew_api.py pyproject.toml uv.lock .gitignore`, `git commit -m "A two-agent crew behind an API"`, `git push` |

Every command from step 3 on is run **inside `mywork\agent_preview`**. Your key is the same `.env` in `adv-genai`. Never add the `.venv` folder to Git: the `.gitignore` in the folder keeps it out. Command Prompt: `xcopy /E /I labs\s08b_agent_preview mywork\agent_preview`. Mac / Linux: `cp -r labs/s08b_agent_preview mywork/agent_preview`.


---

## Session 14 — Prompts that hold up

You continue with `mywork\branch_api.py` from Session 13. The prompt moves into a file, gets four versions, and a small script scores each one. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the eight labelled complaints into your folder | `copy starters\s14_cases.csv mywork\s14_cases.csv` |
| 3 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 4 | Score the prompt (inside `mywork`, after step 2 of the class) | `uv run python check_prompt.py` |
| 5 | Make a new prompt version (inside `mywork`) | `copy prompts\classify_v2.txt prompts\classify_v3.txt`, then change the file name in `branch_api.py` and save |
| 6 | Fell behind? Copy every file as it is at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s14\step3\* mywork\` (step1 to step5) |
| 7 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s14.py` → `9 passed` |
| 8 | Save your work | `cd mywork`, `git add branch_api.py check_prompt.py s14_cases.csv prompts`, `git commit -m "Prompt in a file, four versions, a check"`, `git push`, `cd ..` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s14\step3 mywork\`. Mac / Linux: `cp -r catchup/s14/step3/* mywork/`.

Saving a prompt `.txt` file does not restart the server: switch versions by changing the file name in `branch_api.py`. The real LLM answers the check, so scores differ a little between runs and between students.


## Session 17 — Measure it

You continue with your Session 14 work in `mywork` (`branch_api.py`, `check_prompt.py`, the `prompts` folder). You get a golden set of 20 labelled complaints and a measuring script that is complete except for its counting function, which you write; it gives the prompt in use three numbers and keeps every run in a log. You then decide one experiment with those numbers (a prompt that reasons before it answers), and finish an LLM judge (also a starter) that has a score of its own. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the 20 labelled complaints and the measuring script (a starter) into your folder | `copy starters\s17_golden.csv mywork\golden.csv` and `copy starters\s17_eval_prompt.py mywork\eval_prompt.py` |
| 3 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 4 | Ask your server which prompt it uses (after step 1 of the class) | open `http://127.0.0.1:8008/prompt` |
| 5 | Measure the prompt in use (inside `mywork`, after you have written `score` in step 2 of the class) | `uv run python eval_prompt.py`, then `type eval_log.csv` |
| 6 | Copy the judge's three files (inside `mywork`, in step 5 of the class); `judge.py` is a starter, you write `count_agree` | `copy ..\starters\s17_judge_cases.csv judge_cases.csv`, `copy ..\starters\s17_judge_v1.txt prompts\judge_v1.txt` and `copy ..\starters\s17_judge.py judge.py` |
| 7 | Measure the judge (inside `mywork`) | `uv run python judge.py` |
| 8 | Fell behind? Copy every file as it is at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s17\step3\* mywork\` (step1 to step5) |
| 9 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s17.py` → `11 passed` |
| 10 | Save your work | `cd mywork`, `git add branch_api.py eval_prompt.py judge.py golden.csv judge_cases.csv eval_log.csv prompts`, `git commit -m "Golden set, eval script with a log, a reasoning version, a judge"`, `git push`, `cd ..` |
| 11 | After class: the practice set (three small functions, no key needed) | `copy starters\s17_practice.py mywork\s17_practice.py`, then `uv run pytest tests/test_s17_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s17\step3 mywork\`. Mac / Linux: `cp -r catchup/s17/step3/* mywork/`.

One run of the golden set takes about 100 seconds: the script waits 4 seconds between complaints to stay inside the provider's rate limit. If the last lines show `errors` above 0, wait a minute and run again before you compare anything. The real LLM answers, so your numbers differ a little between runs and between students; the tests use a pretend LLM and check that your measuring tools count correctly. Your key stays in `.env`: never in code, in chat or in a screenshot.


## Session 18 — Attack it

You continue with your Session 17 work in `mywork` (`branch_api.py`, `eval_prompt.py`, `golden.csv`, the `prompts` folder). You attack your own `/classify` with ten hostile complaints, measure how many it resists, and add four defences: security rules in a new prompt version, and three small functions in code. Helper files are given complete; `branch_api.py` is given with the three functions empty, and you write their lines (one, two and three) and one rule of the prompt. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy today's three files into your folder: the ten attacks, the measuring script (complete), and `branch_api.py` with three functions to fill in. The last two replace your Session 17 files, so push those first | `copy starters\s18_attacks.csv mywork\attacks.csv`, `copy starters\s18_eval_prompt.py mywork\eval_prompt.py` and `copy starters\s18_branch_api.py mywork\branch_api.py` |
| 3 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 4 | Measure the attacks (inside `mywork`, after step 1 of the class) | `uv run python eval_prompt.py attacks.csv` → `both N of 10` = attacks resisted |
| 4b | Step 2 of the class: the given security rules, to paste at the end of your `prompts\classify_v6.txt` (inside `mywork`) | `code ..\starters\s18_security_rules.txt` |
| 5 | Measure the golden set again after every defence (inside `mywork`) | `uv run python eval_prompt.py` |
| 6 | Watch three attacks hit your own endpoint with two pretend models (in `adv-genai`; no key, no internet) | `uv run python starters\s18_attack_demo.py` |
| 7 | Fell behind? Copy every file as it is at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s18\step3\* mywork\` (step1 to step5) |
| 8 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s18.py` → `11 passed` |
| 9 | Save your work | `cd mywork`, `git add branch_api.py eval_prompt.py attacks.csv prompts eval_log.csv`, `git commit -m "Attack set, prompt v6, make_safe, guard, tripwire"`, `git push`, `cd ..` |
| 10 | After class: the practice set (three small functions, no key needed) | `copy starters\s18_practice.py mywork\s18_practice.py`, then `uv run pytest tests/test_s18_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s18\step3 mywork\`. Mac / Linux: `cp -r catchup/s18/step3/* mywork/`.

A run of the ten attacks takes about 50 seconds (the script waits 4 seconds between complaints to stay inside the provider's rate limit). The real LLM answers, so the number of attacks resisted differs between students and between runs; it may be 10 of 10. The demo and the tests use pretend models and give the same result on every laptop. Attack only your own endpoint, on your own laptop. Your key stays in `.env`: never in code, in chat or in a screenshot.

## Session 19 — Chat state and memory

Module 3 starts with a new file. You write a second service from an empty editor, `mywork\chat_api.py`: a chat endpoint that keeps one conversation per session and can remember in three ways (everything, a window of the latest messages, or a summary plus the latest messages). You measure all three with the same eight-line conversation. Your branch API is not needed today. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the conversation into your folder | `copy starters\s19_conversation.txt mywork\conversation.txt` |
| 3 | **Terminal B** (after step 1 of the class): start the chat server and leave it running | `cd mywork` then `uv run uvicorn chat_api:app --reload --port 8009` |
| 4 | Try it by hand | browser: `http://127.0.0.1:8009/docs` → `POST /chat` |
| 5 | Play the conversation and count (inside `mywork`, after step 3 of the class) | `uv run python talk.py full-1` → one line per turn, then `input tokens in total` |
| 6 | Switch the memory and measure again | in `chat_api.py` set `MEMORY` to `"full"`, `"window"` or `"summary"`, save, then `uv run python talk.py window-1` (a new name for every run) |
| 7 | See the three memories side by side with a pretend model (in `adv-genai`; no key, no internet) | `uv run python starters\s19_memory_demo.py` (40 turns: add `40`) |
| 8 | Fell behind? Copy today's files as they are at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s19\step3\* mywork\` (step1 to step5) |
| 9 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s19.py` → `12 passed` |
| 10 | Save your work | `cd mywork`, `git add chat_api.py talk.py conversation.txt`, `git commit -m "Chat endpoint with full, window and summary memory"`, `git push`, `cd ..` |
| 11 | After class: the practice set (three small functions, no key needed) | `copy starters\s19_practice.py mywork\s19_practice.py`, then `uv run pytest tests/test_s19_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s19\step3 mywork\`. Mac / Linux: `cp -r catchup/s19/step3/* mywork/`.

The chat server uses port 8009; your branch API keeps port 8008. Every save of `chat_api.py` restarts the server, and a restart empties the conversations: they live in the server's memory. One `talk.py` run takes about half a minute (the script waits 2 seconds between messages to stay inside the provider's rate limit). The real LLM answers, so your token numbers differ from your neighbour's; the demo and the tests use a pretend model and give the same result on every laptop. Your key stays in `.env`: never in code, in chat or in a screenshot.


## Session 20 — Function calling

Your chat endpoint learns to ask for a fact it does not have. You write a second file from an empty editor, `mywork\bank_tools.py` (the bank's loan records and two plain functions), and in `mywork\chat_api.py` from Session 19 you describe those functions to the model, run the one it asks for, and send the result back in a second call. One round trip, built by hand, with no framework. Your branch API is not needed today. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | In `mywork\chat_api.py` set the memory for today | `MEMORY = "full"` |
| 3 | **Terminal B**: start the chat server and leave it running | `cd mywork` then `uv run uvicorn chat_api:app --reload --port 8009` |
| 4 | Try it by hand (a new `session_id` for every try) | browser: `http://127.0.0.1:8009/docs` → `POST /chat` |
| 5 | Run the bank's functions alone (inside `mywork`, after step 1 of the class) | `uv run python bank_tools.py` |
| 6 | See every call of a round trip with a pretend model (in `adv-genai`; no key, no internet; after step 3 of the class) | `uv run python starters\s20_tool_demo.py` |
| 7 | Fell behind? Copy today's files as they are at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s20\step3\* mywork\` (step1 to step5) |
| 8 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s20.py` → `12 passed` |
| 9 | Save your work | `cd mywork`, `git add chat_api.py bank_tools.py`, `git commit -m "Function calling: one bounded tool round trip"`, `git push`, `cd ..` |
| 10 | After class: the practice set (three small functions, no key needed) | `copy starters\s20_practice.py mywork\s20_practice.py`, then `uv run pytest tests/test_s20_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s20\step3 mywork\`. Mac / Linux: `cp -r catchup/s20/step3/* mywork/`.

No working `chat_api.py` from Session 19? Copy `catchup\s20\step1`: it holds the Session 19 file and today's first file. The model never runs your function: it sends back a request (a name and arguments), and your code runs it. One answer that needs a tool costs two calls to the model. The real LLM decides for itself whether to ask for a tool, so use a new `session_id` for every try; the demo and the tests use a pretend model and give the same result on every laptop. `tests/test_s19.py` still passes with today's file (the `git pull` brings a small change to it). Your key stays in `.env`: never in code, in chat or in a screenshot.


## Session 20b — Function calling II: the tool loop by hand

One round trip becomes a loop. You start from two starter files that replace your Session 20 files: the plumbing is given, and you write the lines that matter (about thirteen, in five steps). In `mywork\bank_tools.py` you finish `to_rupees`, a tool that calls **your own branch API** over HTTP. In `mywork\chat_api.py` you read the given function `tool_loop`, let the model ask again (`choice`), give the loop a limit (`MAX_ROUNDS`), fill a trace of every round, switch on a tool that writes (`open_application`) and stop it from running twice in one turn (`allowed`). No framework. Today both of your services run. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Push your Session 20 work first (inside `mywork`), then get today's files (in the `adv-genai` folder) | `git push`, then `git pull` |
| 2 | Copy the two starters over your Session 20 files (in `adv-genai`) | `copy starters\s20b_bank_tools.py mywork\bank_tools.py` and `copy starters\s20b_chat_api.py mywork\chat_api.py` |
| 3 | **Terminal A**: start your branch API and leave it running (no `--reload` today) | `cd mywork` then `uv run uvicorn branch_api:app --port 8008` |
| 4 | **Terminal B**: start the chat server and leave it running | `cd mywork` then `uv run uvicorn chat_api:app --reload --port 8009` |
| 5 | Try it by hand (a new `session_id` for every try) | browser: `http://127.0.0.1:8009/docs` → `POST /chat` |
| 6 | Run the bank's functions alone (inside `mywork`, after step 1 of the class) | `uv run python bank_tools.py` |
| 7 | See every call of the loop with a pretend model (in `adv-genai`; no key, no internet; the branch API must be running) | `uv run python starters\s20b_loop_demo.py` |
| 8 | Check one step (in `adv-genai`) | `uv run pytest tests/test_s20b.py -k step1` (step1 to step5) |
| 9 | Fell behind? Copy today's files as they are at the end of that step, with the later steps still open (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s20b\step3\* mywork\` (step1 to step5) |
| 10 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s20b.py` → `15 passed` |
| 11 | Save your work | `cd mywork`, `git add chat_api.py bank_tools.py`, `git commit -m "Function calling II: the tool loop, a limit, a trace"`, `git push`, `cd ..` |
| 12 | After class: the practice set (three small functions, no key needed) | `copy starters\s20b_practice.py mywork\s20b_practice.py`, then `uv run pytest tests/test_s20b_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s20b\step3 mywork\`. Mac / Linux: `cp -r catchup/s20b/step3/* mywork/`.

In the starters every place for your code is marked `# ---- YOUR CODE: step N`, with a comment that says what to write. Until you write step 2, the starter behaves like your Session 20 file: one round of tools. No working `branch_api.py`? Copy the Session 18 files: `Copy-Item -Recurse -Force catchup\s18\step5\* mywork\`. The branch API runs without `--reload` today, so that a save of `chat_api.py` does not restart it and empty its list of applications. A loop costs one model call per round, and every call sends the whole list of messages again; `MAX_ROUNDS` is your limit. `open_application` really creates a record in your branch API: a tool that writes is not a tool that reads. The tests bring their own pretend branch service, so your servers need not run for them; the demo uses your real branch API. `tests/test_s19.py` and `tests/test_s20.py` still pass with today's files (the `git pull` brings a small change to `tests/test_s20.py`). Your key stays in `.env`: never in code, in chat or in a screenshot.


---

## Session 21 — LangChain: the same turn, written with a framework

You write the chat turn of Session 20b a second time, with LangChain, in a new file: `mywork\lc_chat.py`. You start from one starter file: the plumbing is given, and you write the lines that matter (about sixteen short ones, in five steps). The model becomes an object (`ChatOpenAI`), a prompt, the model and a parser are joined with the pipe, your `emi` function becomes a tool with a decorator, you write your tool loop again with LangChain's pieces, and then LangChain runs the loop in one line (`create_agent`) and you put your two rules of Session 20b back into it. Your `chat_api.py` is not touched; `bank_tools.py` and your branch API are used as they are. **Two new packages** (`langchain`, `langchain-openai`): run `uv sync` once.

| # | Step | Command |
|---|---|---|
| 1 | Push your Session 20b work first (inside `mywork`), then get today's files and the two new packages (in the `adv-genai` folder, with no server running) | `git push`, then `git pull` and `uv sync` |
| 2 | Copy the starter (a new file; nothing of yours is replaced) | `copy starters\s21_lc_chat.py mywork\lc_chat.py` |
| 3 | **Terminal A**: start your branch API and leave it running (no `--reload`) | `cd mywork` then `uv run uvicorn branch_api:app --port 8008` |
| 4 | Run one step at a time (in `adv-genai`); the number is the step | `uv run python mywork\lc_chat.py 1` (1 to 5) |
| 5 | See what LangChain really sends, and compare your loop with LangChain's loop, with a pretend model (in `adv-genai`, after step 4; no key, no internet; the branch API must be running) | `uv run python starters\s21_lc_demo.py` |
| 6 | Check one step (in `adv-genai`) | `uv run pytest tests/test_s21.py -k step1` (step1 to step5) |
| 7 | Fell behind? Copy today's file as it is at the end of that step, with the later steps still open (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s21\step3\* mywork\` (step1 to step5) |
| 8 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s21.py` → `14 passed` |
| 9 | Save your work | `cd mywork`, `git add lc_chat.py`, `git commit -m "Session 21: the chat turn with LangChain"`, `git push`, `cd ..` |
| 10 | After class: the practice set (three small tasks, no key needed) | `copy starters\s21_practice.py mywork\s21_practice.py`, then `uv run pytest tests/test_s21_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s21\step3 mywork\`. Mac / Linux: `cp -r catchup/s21/step3/* mywork/`.

In the starter every place for your code is marked `# ---- YOUR CODE: step N`, with a comment that says what to write. A step that is not written yet answers `Step N is not written yet`; that is not an error. `lc_chat.py` uses your finished `bank_tools.py` of Session 20b; if you do not have it: `copy catchup\s20b\step5\bank_tools.py mywork\bank_tools.py`. No working `branch_api.py`? Copy the Session 18 files: `Copy-Item -Recurse -Force catchup\s18\step5\* mywork\`. `ModuleNotFoundError: No module named 'langchain'` means `uv sync` was not run. The versions are pinned in `uv.lock` (langchain 1.6.0, langchain-core 1.9.4, langchain-openai 1.1.9): code from older LangChain tutorials, and from AI assistants that learned from them, often does not run on these. LangChain reads your key from `.env` with `os.getenv`, as your own code did. The key lives in `.env` only: never in code, in chat, in a screenshot or in a question to an AI assistant.

---

## Session 22 — LiteLLM: one call, many models, a fallback and a bill

Until today the name of the model sat in `.env` and your code talked to one provider. Today the model becomes a **setting**: a string such as `groq/openai/gpt-oss-20b`. You write a new file, `mywork\lite_chat.py`, with LiteLLM, from one starter: the plumbing is given, and you write the lines that matter (seventeen short ones, in five steps). One call with `completion(...)`; the same code with a second model; a `Router` with two names of your own (`setu-chat`, `setu-backup`) that asks the backup when the main model fails; the bill of one answer in rupees; and a function `answer` that gives the customer a sentence in every case and writes one line into a log. No server is needed today, and none of your earlier files is touched. **One new package** (`litellm`): run `uv sync` once.

| # | Step | Command |
|---|---|---|
| 1 | Push your Session 21 work first (inside `mywork`), then get today's files and the new package (in the `adv-genai` folder, with no server running) | `git push`, then `git pull` and `uv sync` |
| 2 | Copy the starter (a new file; nothing of yours is replaced) | `copy starters\s22_lite_chat.py mywork\lite_chat.py` |
| 3 | Run one step at a time (in `adv-genai`); the number is the step | `uv run python mywork\lite_chat.py 1` (1 to 5) |
| 4 | See what your Router does when a model is busy, down or gone, with a pretend provider (in `adv-genai`, after the first half of step 3; no key, no internet) | `uv run python starters\s22_lite_demo.py` (only part 2: add ` 2`) |
| 5 | Check one step (in `adv-genai`) | `uv run pytest tests/test_s22.py -k step1` (step1 to step5) |
| 6 | Fell behind? Copy today's file as it is at the end of that step, with the later steps still open (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s22\step3\* mywork\` (step1 to step5) |
| 7 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s22.py` → `13 passed` |
| 8 | Save your work | `cd mywork`, `git add lite_chat.py`, `git commit -m "Session 22: one call, many models, with LiteLLM"`, `git push`, `cd ..` |
| 9 | After class: the practice set (three small tasks in plain Python, no key needed) | `copy starters\s22_practice.py mywork\s22_practice.py`, then `uv run pytest tests/test_s22_practice.py -k easy` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s22\step3 mywork\`. Mac / Linux: `cp -r catchup/s22/step3/* mywork/`.

In the starter every place for your code is marked `# ---- YOUR CODE: step N`, with a comment that says what to write. A step that is not written yet answers `Step N is not written yet`; that is not an error. `ModuleNotFoundError: No module named 'litellm'` means `uv sync` was not run. The first word of a model string is the provider: `groq/openai/gpt-oss-20b` goes to Groq; `openai/gpt-oss-20b`, without `groq/` in front, would be sent to another company, together with your key. The second model is `openai/gpt-oss-120b`; if Groq no longer offers it, run `uv run python list_models.py`, choose another model and add a line `BACKUP_MODEL=<name>` to `.env` (and a line for it to `PRICES` in your file). The prices in `PRICES` are dollars for one million tokens, read from Groq's model page; prices change, so check the page before you rely on a bill. The version is pinned in `uv.lock` (litellm 1.80.0). LiteLLM gets your key from `.env` through `os.getenv("API_KEY")`, as your own code did. The key lives in `.env` only: never in code, in chat, in a screenshot or in a question to an AI assistant.

---

## New joiners: catch-up 1 (how LLMs work)

For students who joined after Session 12. It covers Sessions 9 to 12 in one sitting, with no code to write. First run the setup check, then the demos, one at a time, from the `adv-genai` folder:

```powershell
uv sync
uv run pytest tests/test_setup.py          # 3 passed
uv run python starters/nj1_demos.py tokens
```

The other demos are `temperature`, `forget`, `remember`, `chat`, `cutoff`, `errors` and `model`. Each one is explained in the session; `starters/nj1_demos.py` lists them at the top.

## New joiners: catch-up 2 (Python, part 1)

For students who have not done Sessions 3 to 5. You type one small program from an empty file, `mywork\nj2_counter.py` (the loan counter of Setu Bank), and rewrite it in seven steps: values and names, decisions, dicts with a list and a loop, functions, errors, a class, and two files with an import and a setting. No key is needed and nothing is installed.

| # | Step | Command |
|---|---|---|
| 1 | Get the files (in the `adv-genai` folder) | `git pull` |
| 2 | Create your file and open it | `code mywork\nj2_counter.py` |
| 3 | Run it after every change | `uv run python mywork\nj2_counter.py` |
| 4 | Check one step at a time | `uv run pytest tests/test_nj2.py -k step1` (then `step2` ... `step7`) |
| 5 | Fell behind? Copy the file as it is at the end of that step | `copy catchup\nj2\step3\nj2_counter.py mywork\nj2_counter.py` (step1 to step6) · step 7 has two files: `Copy-Item -Force catchup\nj2\step7\* mywork\` |
| 6 | **Checkpoint** after step 7 | `uv run pytest tests/test_nj2.py` → `12 passed` |
| 7 | Save your work | `cd mywork`, `git add nj2_counter.py nj2_report.py`, `git commit -m "New-joiner catch-up 2: the loan counter"`, `git push`, `cd ..` |

Mac / Linux: `cp catchup/nj2/step3/nj2_counter.py mywork/nj2_counter.py`, and `/` instead of `\` in paths.

After a catch-up copy the tests of the later steps fail: that is correct, the copy is the file at the end of that step. Afterwards, do the four labs of Sessions 3, 4, 4b and 5 (the tables further up this page), one a day: `clean_text.py`, `loan_rules.py`, `bank.py` (check it with `uv run pytest tests/test_s04b.py -k build` → `6 passed`) and the `loanapp` package. Your key stays in `.env`: never in code, in chat or in a screenshot.

## New joiners: catch-up 3 (Python, part 2)

For students who have not done Sessions 6 to 8. You type two small files from empty: `mywork\nj3_client.py`, a program that calls a server (JSON, a GET request, a POST request and what can go wrong), and `mywork\nj3_api.py`, a service of your own (a Pydantic model, FastAPI, a POST endpoint, `async` and `await`). The service is your loan counter of catch-up 2 with a door in front of it, so `mywork\nj2_counter.py` must be there (missing? `copy catchup\nj2\step7\nj2_counter.py mywork\nj2_counter.py`). No key is needed and nothing is installed.

| # | Step | Command |
|---|---|---|
| 1 | Get the files (in the `adv-genai` folder) | `git pull` |
| 2 | In a **second terminal**, start the practice head office and leave it running | `uv run python tools\head_office.py` |
| 3 | Steps 1 to 3: create the client, and run it after every change | `code mywork\nj3_client.py` · `uv run python mywork\nj3_client.py` |
| 4 | Step 4: create the service file, and run it once as a plain file | `code mywork\nj3_api.py` · `uv run python mywork\nj3_api.py` |
| 5 | From step 5, in a **third terminal**: serve it from inside `mywork` (it restarts when you save) | `cd mywork` then `uv run uvicorn nj3_api:app --reload --port 8011` |
| 6 | Try your service in the browser | `http://127.0.0.1:8011/docs` |
| 7 | Check one step at a time (first terminal, in `adv-genai`) | `uv run pytest tests/test_nj3.py -k step1` (then `step2` ... `step7`) |
| 8 | Fell behind? Copy the files as they are at the end of that step | `Copy-Item -Force catchup\nj3\step3\* mywork\` (step1 to step7) |
| 9 | **Checkpoint** after step 7 | `uv run pytest tests/test_nj3.py` → `18 passed` |
| 10 | Save your work | `cd mywork`, `git add nj3_client.py nj3_api.py`, `git commit -m "New-joiner catch-up 3: a client and a service"`, `git push`, `cd ..` |

Mac / Linux: `cp catchup/nj3/step3/* mywork/`, and `/` instead of `\` in paths. If Windows asks whether Python may use the network, click **Allow**. Port busy? Use `--port 8012`, and that number in `COUNTER_URL` in your client.

After a catch-up copy the tests of the later steps fail: that is correct, the copy is the state at the end of that step. The tests start their own head office and call your service directly, so nothing needs to be running for them. Afterwards, do the three labs of Sessions 6, 7 and 8 (the tables further up this page), one a day: `head_office_client.py`, `async_branch.py` and `branch_api.py`; then follow the table of Session 13. `demo-key` is the practice key of the head office, printed on its front page. Your real key stays in `.env`: never in code, in chat or in a screenshot.

## Git and your work repository (`mywork`)

You use two repositories, in two directions:

| Repository | Where | What you do there |
|---|---|---|
| **Course repository** (this one) | `Documents\adv-genai` | `git pull` at the start of every session. Never commit or push here. |
| **Your work repository** | `Documents\adv-genai\mywork` | Everything you build in class. `git add` → `git commit` → `git push` to **your own** GitHub. |

`mywork` sits inside this folder but is its own repository with its own history. This repository ignores it (`mywork/` is in `.gitignore`), so the two never mix.

**Set it up once** (Git identity first if this laptop has never committed: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`):

| # | Step | Command |
|---|---|---|
| 1 | On github.com create an **empty** repository (no README, no .gitignore), e.g. `adv-genai-work` | — |
| 2 | Create the folder and make it a repository | `cd ~\Documents\adv-genai` · `mkdir mywork` · `cd mywork` · `git init -b main` |
| 3 | First commit | create `notes.md` · `git add notes.md` · `git commit -m "Start my work repository"` |
| 4 | Link it to your GitHub repository and push | `git remote add origin https://github.com/<you>/adv-genai-work.git` · `git push -u origin main` |

The first push opens a browser window to sign in to GitHub once (Git Credential Manager). Already have `mywork` from an earlier session? Check with `git remote -v` inside it: if it lists your GitHub repository, you are done.

**Every session:** `git pull` in `adv-genai` · work inside `mywork` · end with `git add` → `git commit -m "..."` → `git push` inside `mywork`. Commands run from `mywork` still find the `.env` in `adv-genai`, because `load_dotenv()` searches parent folders; never create a second `.env` inside `mywork`.

**Secrets:** `.env` is in `.gitignore`, so `git add` ignores it. If a key ever reaches a commit it is public within minutes — revoke it in the Groq console and create a new one.

---

## Troubleshooting — the errors that cover almost everything

**`uv` is not recognized** — you did not reopen the terminal. Close every terminal (including VS Code's) and open again. Still failing → step 3b.

**401 invalid API key** — open `.env` (not `.env.example`). No quotes around the key, no trailing space, not the placeholder. If in doubt, create a new key in the Groq console and paste it again.

**Model not found (404)** — the pinned model was retired. Run `uv run python list_models.py` and tell the instructor; do not change `MODEL` on your own.

**429 rate limit** — the free tier was busy. Wait 30 seconds and run again; if it keeps happening, switch `.env` to Ollama.

**Ollama: model not found / connection refused** — not found → `ollama pull llama3.2:3b`. Connection refused → Ollama is not running: check the tray icon, or run `ollama serve` in a second terminal.

Also seen: a warning that `UV_NATIVE_TLS` is deprecated — harmless, ignore. `uv version` (no dashes) errors outside a project — use `uv self version`.

---

## Keys
You create your own free Groq key at console.groq.com. It lives in `.env` and nowhere else. If it ever appears in chat, code or a screenshot, revoke it in the console immediately and create a new one.

## Layout
```
hello.py                          Session 9a first call
list_models.py                    which models your key can use
tests/test_setup.py               Session 9a checkpoint (3 tests)
tests/test_s03.py                 Session 3 checkpoint: reads mywork/clean_text.py (8 tests)
starters/s03_clean_text.py        Session 3 starter: copy to mywork/clean_text.py
tests/test_s04.py                 Session 4 checkpoint: reads mywork/loan_rules.py (8 tests; -k build1 ... build4)
starters/s04_loan_rules.py        Session 4 starter: copy to mywork/loan_rules.py
starters/s04_hints.md             Session 4 hints: three levels for each build
tests/test_s04_practice.py        Session 4 practice: reads mywork/s04_practice.py (-k easy / medium / hard)
starters/s04_practice.py          Session 4 practice starter: copy to mywork/s04_practice.py
tests/test_s04b.py                Session 4b checkpoint: reads mywork/college.py and mywork/bank.py (9 tests; -k college, build1 ... build4)
starters/s04b_bank.py             Session 4b starter: copy to mywork/bank.py
starters/s04b_hints.md            Session 4b hints: three levels for each build
tests/test_s04b_practice.py       Session 4b practice: reads mywork/s04b_practice.py (-k easy / medium / hard)
starters/s04b_practice.py         Session 4b practice starter: copy to mywork/s04b_practice.py
tests/test_s05.py                 Session 5 checkpoint: reads the package mywork/loanapp (10 tests)
starters/s05_loanapp/             Session 5 starter folder: copy to mywork/loanapp
tests/test_nj2.py                 New-joiner catch-up 2 checkpoint: reads mywork/nj2_counter.py and nj2_report.py (12 tests; -k step1 ... step7)
catchup/nj2/                      New-joiner catch-up 2: the file at the end of each step (step1 ... step7)
tests/test_nj3.py                 New-joiner catch-up 3 checkpoint: reads mywork/nj3_client.py and nj3_api.py (18 tests; -k step1 ... step7)
catchup/nj3/                      New-joiner catch-up 3: the files at the end of each step (step1 ... step7)
tools/head_office.py              Sessions 6-7 practice API ("the head office"): uv run python tools/head_office.py  (S7: add --slow 1)
tests/test_s06.py                 Session 6 checkpoint: reads mywork/head_office_client.py (8 tests; -k step1 ... step5)
catchup/s06/step1.py ... step5.py Session 6 catch-up files: the whole file at the end of each step
starters/s06_raw_llm_call.py      Session 6: an LLM call made with plain HTTP, no SDK
tests/test_s06_practice.py        Session 6 practice: reads mywork/s06_practice.py (-k easy / medium / hard)
starters/s06_practice.py          Session 6 practice starter: copy to mywork/s06_practice.py
tests/test_s07.py                 Session 7 checkpoint: reads mywork/async_branch.py (8 tests; -k step1 ... step5)
catchup/s07/step1.py ... step5.py Session 7 catch-up files: the whole file at the end of each step
starters/s07_llm_together.py      Session 7: three LLM questions, one by one and then together
tests/test_s07_practice.py        Session 7 practice: reads mywork/s07_practice.py (-k easy / medium / hard)
starters/s07_practice.py          Session 7 practice starter: copy to mywork/s07_practice.py
tests/test_s08.py                 Session 8 checkpoint: reads mywork/branch_api.py (9 tests; -k step1 ... step5)
catchup/s08/step1.py ... step5.py Session 8 catch-up files: the whole file at the end of each step
tests/test_s08_practice.py        Session 8 practice: reads mywork/s08_practice.py (-k easy / medium / hard)
starters/s08_practice.py          Session 8 practice starter: copy to mywork/s08_practice.py
starters/s08_starlette_demo.py    Session 8 demo: the same small server with Starlette only (run it, do not type it)
tests/test_s13.py                 Session 13 checkpoint: reads mywork/branch_api.py (9 tests; -k step1 ... step5; pretend LLM)
catchup/s13/step0.py ... step5.py Session 13 catch-up files (step0 = the finished Session 8 file)
starters/s13_repair_demo.py       Session 13 demo: shows the repair in your own file with a pretend LLM
tests/test_s13_practice.py        Session 13 practice: reads mywork/s13_practice.py (-k easy / medium / hard)
starters/s13_practice.py          Session 13 practice starter: copy to mywork/s13_practice.py
tests/test_s14.py                 Session 14 checkpoint: reads mywork/branch_api.py, check_prompt.py and prompts/ (9 tests)
catchup/s14/step1 ... step5       Session 14 catch-up folders: every file at the end of each step
starters/s14_cases.csv            Session 14: eight labelled complaints; copy to mywork/s14_cases.csv
labs/s08b_agent_preview/          Session 8b: CrewAI lab with its own pyproject.toml, tests, catch-up files and peek_inside.py; copy to mywork/agent_preview
tests/test_s09a.py                checks the Session 9a notebook (offline, 6 tests)
tests/test_s09b.py                Session 9b checkpoint (5 tests)
module01/s09a_first_call.ipynb    Session 9a notebook: hello.py rebuilt cell by cell
module01/terms_s09a.md            every new term from Session 9a, and where it comes back
module01/s09b_tokens.ipynb        Session 9b notebook: tokens, usage, cost, context window, embeddings
module01/tokens_utils.py          Session 9b helpers (count_tokens, cost_inr, wrapper_size, nearest ...)
module01/embeddings_10words.json  cached nomic-embed-text vectors for the ten words (no Ollama needed)
module01/reading_tokens.md        Session 9b pre-read
module01/terms_s09b.md            every new term from Session 9b, and where it comes back
cheatsheet/python-for-agents.md   the six Python patterns agents use
guides/Environment_Setup_Guide.docx  step-by-step setup guide with every fix (Session 9a)
mywork/                           your own work repository (ignored by this one; pushed to your GitHub)
.env.example                      copy to .env
pyproject.toml + uv.lock          pinned dependencies (uv sync)
```
Modules are added as the course progresses (`module01/ … module14/`).
