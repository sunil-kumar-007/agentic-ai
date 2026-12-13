# BUILD LOG: adv-genai

One entry per build run, newest first. `PLAN.md` says what is planned and built.

## How the public parts reach GitHub

A build run writes every file into the local folder `E:\adv-genai`. It cannot push: a push from the build connection was tested on 6 December 2026 and GitHub access from it is read-only. Each entry below ends with the exact commands for Ajit to run in a terminal on the laptop. `instructor/` and `student-pack/` are ignored by Git and are never pushed.

---

## 2026-12-13 · S17 teaching script revised for flow and clarity (at Ajit's request)

Not a build run. Ajit asked for the S17 script to be read for flow and clarity, then rebuilt. S17 is taught on Monday 14 December 2026.

**Changed** (local only): `instructor\S17\source\script.md` and `instructor\S17\S17_Teaching_Script.pdf` (30 pages).
- Catch-up command corrected in 15 places: `catchup\s17\stepN\* mywork\` (the backslash before `*` had been lost when the source was rebuilt from the PDF; the deck and the README were already right).
- Step 4: two `ren` commands first, so that the S14 homework files `classify_v5.txt` and `classify_v6.txt` are not overwritten by today's v5. The decision rule (two cases or more) is said before the run. Everybody returns to v4 at the end.
- Two typed blocks that were split across lines are whole again (the second `Answer:` line of v5, the test complaint).
- 0:08: the G09 discussion is finished before the look back at the EMI case. Notes for the instructor are taken out of the spoken lines.
- Smaller: evening greeting, a fallback if the homework was not done, slide 9 and its six jobs, `type` and the lazy-judge line explained, the terms slide cut to twenty seconds, "About the outputs" and "Before class" brought up to date.

**Not changed:** the deck (slide 12 does not show the two `ren` commands; they are in the script only), the student pack, the starters, the tests, the catch-up files.

**To push before the class.** On 13 December the two starters were not on GitHub. Without them the copy command at 0:00 fails for students.

```powershell
git add starters/s17_eval_prompt.py starters/s17_judge.py catchup/s17/step2/eval_prompt.py
git commit -m "Session 17: eval and judge scripts as starters"
git push
```

**UNVERIFIED until dry run:** the second run on v4 and the run on v5 (dry-run points 3 and 4); the two `ren` commands and the `Copy-Item` command on Windows; the clock after the change to starters.

---

## 2026-12-13 · Built S22 "LiteLLM: one call, many models, a fallback and a bill"

Eighth build run. One session (pace rule: seven built class sessions were waiting to be taught: S14, S17, S18, S19, S20, S20b, S21). No new note from Ajit about a built session was found in PLAN.md or BUILD_LOG.md (both unchanged since the last run), so nothing was corrected before building. The proposed corrections for S18 in `DRYRUN_LOG.md` (8 Dec) are still marked there as "not applied" and waiting for your decision; I did not touch them. S19 and S20 are still in the dictation format (see Next).

**The laptop went offline during this run** (about forty minutes after the start). Everything I needed had been staged by then, so the build was finished in the cloud workspace. How the files reached `E:\adv-genai` is in "Delivery" below.

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only at the start of this run: the files of 10, 11 and 12 December (NJ3, the S17 and S18 changes, S20b, S21) were **still not pushed**, so this block pushes everything together. **Before the push, on your laptop: stop any running server and run `uv sync`** (one new package today, two from S21).

```powershell
git add README.md PLAN.md BUILD_LOG.md pyproject.toml uv.lock
git add catchup/s22 catchup/s21 catchup/s20b catchup/nj3 catchup/s17/step2/eval_prompt.py
git add catchup/s18/step1/branch_api.py catchup/s18/step2/branch_api.py catchup/s18/step3/branch_api.py catchup/s18/step4/branch_api.py
git add tests/test_s22.py tests/test_s22_practice.py tests/test_s21.py tests/test_s21_practice.py tests/test_s20b.py tests/test_s20b_practice.py tests/test_s20.py tests/test_nj3.py
git add starters/s22_lite_chat.py starters/s22_lite_demo.py starters/s22_practice.py
git add starters/s21_lc_chat.py starters/s21_lc_demo.py starters/s21_practice.py
git add starters/s20b_bank_tools.py starters/s20b_chat_api.py starters/s20b_loop_demo.py starters/s20b_practice.py
git add starters/s17_eval_prompt.py starters/s17_judge.py
git add starters/s18_eval_prompt.py starters/s18_branch_api.py starters/s18_security_rules.txt
git commit -m "Session 22: LiteLLM (from scratch); Session 21; Session 20b; new-joiner catch-up 3; Sessions 17 and 18 as fill-ins"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "Session 22 — LiteLLM: one call, many models, a fallback and a bill", placed after Session 21 and before the new-joiner sections. No existing text removed.
- `pyproject.toml` (one line added: `litellm>=1.80,<1.81`) and `uv.lock` (re-locked: 17 packages added, among them litellm 1.80.0, aiohttp 3.14.5, tokenizers 0.23.3, huggingface-hub 2.7.0; no existing package changed its version, `openai` stays 1.109.1).
- `starters/s22_lite_chat.py`: the starter. Students copy it to `mywork\lite_chat.py` (a new file; nothing of theirs is replaced). Every place for their code is marked `# ---- YOUR CODE: step N` with a comment that says what to write.
- `catchup/s22/step1` to `step5` (each folder: `lite_chat.py` as it is at the end of that step, with the later steps still open as in the starter).
- `tests/test_s22.py` (13 tests, `-k step1` to `-k step5`), `tests/test_s22_practice.py` (6).
- `starters/s22_lite_demo.py` (a pretend provider behind real HTTP on the laptop with our two models, which the demo switches to well, busy 429, down 503 or gone 404; LiteLLM is pointed at it; five situations, each with a fresh Router from the student's `make_router`; PART 1 through the student's `ask`, PART 2 through the student's `answer`, with the student's `LOG`), `starters/s22_practice.py`.
- `PLAN.md` (Built filled for S22), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S22\`: `S22_LiteLLM_Deck.pptx` (20 slides, speaker notes), `S22_Teaching_Script.pdf` (37 pages), `reference\` (`lite_chat.py`, `s22_practice.py` solution).
- `instructor\S22\source\`: `script.md`, `notes.md`, `primer.md`, `cheatsheet.md`, `revision.md`, `answers.md`, `body_s22.js`, `img\` (six diagrams, rendered from the deck), `lite_chat_master.py` with `gen_lite_chat.py` (one annotated file from which the starter, the five catch-up files and the reference are generated: `python gen_lite_chat.py out`), and `standin_provider.py` (the local stand-in for the provider that produced the model sentences of the OUTPUT blocks). All documents were built with `build_notes_v3.js`.
- `student-pack\S22_litellm\`: six watermarked PDFs (primer 2 pages, slides 20, notes 15, cheatsheet 3, revision 2, revision_answers 2). One row and one line added to `student-pack\README.md`.

**What Session 22 is**
- A new file `mywork\lite_chat.py`, a script, run with a step number from `adv-genai` (`uv run python mywork\lite_chat.py 3`). No server, no tools, one terminal. `chat_api.py`, `lc_chat.py`, `bank_tools.py` and the branch API are not used and not touched. One question for the whole class ("What is a fixed deposit?"): the session is about what happens around a call, not about answers.
- The idea in one sentence: the model becomes a setting; LiteLLM gives one call for every provider, asks the next model when the first one fails and can price an answer; which models, in which order, how long a customer waits and what the customer reads when everything fails are still our decisions.
- What is given and what students write (seventeen short lines). Step 1: `MAIN = "groq/" + os.getenv("MODEL")` and the one line of `ask_once` (`completion(...)`). Step 2: the three lines of the loop in `compare` (MAIN and BACKUP, the same code). Step 3, in two halves: the two entries of the Router's list (`entry("setu-chat", main), entry("setu-backup", backup)`), then the line `fallbacks=[{"setu-chat": ["setu-backup"]}]`; step 3 and the demo are run after each half. Step 4: four lines in `bill` (tokens times the prices of the model that answered, dollars and rupees). Step 5: six lines in `answer` (`try`, `except Exception`, a line in `LOG` on both roads, the `SORRY` sentence).
- The three predictions and where the students' own file settles them: changing the model string changes only the model name in the request (step 2); a busy main model with one retry and one fallback costs three calls and the backup answers (step 3, demo situation 2); the 120b model is about twice as dear, not six times (step 4).
- The scoreboard (pretend provider, five situations, three versions of the file): without the `fallbacks` line four of five situations end in an error for the customer; with it four of five end in an answer and "both down" still ends in `ServiceUnavailableError` after four calls; with `answer()` all five end in a sentence, the last one in the SORRY sentence, and every question leaves a line in the log.
- Two findings from running LiteLLM that became teaching points: (1) the cohort's `MODEL` value begins with `openai/`, so a model string without `groq/` in front is read by LiteLLM as provider OpenAI: the call and the key would go to another company (step 2 prints how LiteLLM reads both strings, without making that call); (2) the price list inside litellm 1.80.0 has older prices for both models than Groq's page, so step 4 prints the students' own figure and LiteLLM's figure side by side.

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the new lock file: litellm 1.80.0, openai 1.109.1, langchain 1.6.0, FastAPI and Pydantic as before; no real model)
- `tests/test_s22.py`: 13 passed, twice, on the delivered files, in a fresh copy built from the delivered `pyproject.toml` and `uv.lock` (`uv lock --check` passes). Together with the practice tests: 19 passed, twice.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails every later step (test counts per step 2, 2, 4, 2, 3). On the untouched starter all 13 fail, each with a message that names the step and the catch-up command. After the first half of step 3 (two entries, no fallbacks line) `-k step3` gives 2 failed, 2 passed.
- With the S20b step 5 files, the S21 step 5 file and the S22 step 5 file together in `mywork`: `tests/test_s20.py tests/test_s20b.py tests/test_s21.py`: 41 passed; with `tests/test_s22.py`: 54 passed. No older test was changed. `tests/test_s19.py`: 10 passed and 2 failed here, and only because I had not staged `conversation.txt` and `talk.py` before the laptop went offline (the two failing tests are the ones that read those files); S22 touches nothing of Session 19. **`test_s13.py`, `test_s14.py`, `test_s17.py` and `test_s18.py` were not run in this run** (their `mywork` files were not staged); the lock file adds packages and changes none, so I expect no effect, and dry-run point 2 confirms it.
- Practice: `tests/test_s22_practice.py`: 6 failed with the starter, 6 passed with the reference solution, twice; `-k easy` 2 passed.
- `lite_chat.py` run with step numbers 1 to 5 at every state (starter, each catch-up folder, the first half of step 3), against a local stand-in for the provider over HTTP with `MODEL=openai/gpt-oss-20b`: these runs are the OUTPUT blocks of the script. Everything LiteLLM builds, prints or decides in them is real (the `ModelResponse` type, how it splits a model string, who is asked next, the names of the errors, `answered by ... after 1 fallback(s)`, its own cost figure); the model's sentences and the token counts are the stand-in's (it counts words) and are labelled so.
- `starters/s22_lite_demo.py` run after the first half of step 3, after step 3, after step 4 (PART 2 says it needs step 5) and after step 5, several times: the same output each time except the seconds. The scoreboard on slide 14 and the log lines in the script and the notes are from these runs.
- LiteLLM behaviour observed with litellm 1.80.0 and quoted in the material: with `num_retries=1` a 429 or a 503 gives two calls to the main model and then the backup, after 1.3 to 2.4 seconds; a 404 or a 401 gives no retry and goes straight to the fallback; after a 404 the main model was left out for about five seconds (asked again at 5.1 s in a timed run); both models down: four calls, 3 to 4 seconds; a misspelled name in `fallbacks` is accepted without any message.
- Every error message quoted in the script, the notes and the cheat sheet was produced by running, except those listed below.
- Break it items 1 (`num_retries=3`: four calls to the main model and about six seconds in situation 3; eight calls and about twelve seconds in situation 5), 2 (the misspelled name) and 3 (a price deleted: the backup answers and the customer gets `KeyError`) were run with the pretend provider.
- Facts checked on the web on 13 Dec 2026: Groq lists `openai/gpt-oss-20b` and `openai/gpt-oss-120b` as production models with no deprecation notice; prices 0.17 / 0.36 and 0.33 / 0.71 dollars for one million tokens in / out (console.groq.com/docs/models; a pricing tracker reports the rise as of 1 Dec 2026); rate limits 30 requests a minute for both; the LiteLLM Groq provider uses `groq/<model>`; the March 2026 PyPI incident (litellm 1.82.7 and 1.82.8 malicious on 24 March 2026, releases 1.78.0 to 1.82.6 audited as clean; LiteLLM's security notice and advisory PYSEC-2026-2); the latest litellm on PyPI is 1.113.4.
- The deck validated with the pptx skill's `validate.py`; every slide and every PDF page rendered and looked at; fixed: tight text in the Try it card of slide 10, log lines that wrapped (the log line of the file was made shorter), a nearly empty page and tables and callouts that split in the notes, an empty page and a split table in the cheat sheet. Left as it is: in the script's demo blocks the line `the customer reads: ...` of the backup model still wraps onto a second line.

**UNVERIFIED until dry run** (every EXPECT; real provider needed). The script's "Dry run" section has ten points.
S22 script:
1. 0:00: `uv sync` on Windows installs `litellm` and its 16 packages without an error; `hello.py` answers.
2. Step 1 (0:17): the call goes through to Groq with litellm 1.80.0. **The first thing I need from the dry run.** litellm 1.80.0 reads a field `service_tier` from Groq's reply and fails without it (seen with my first stand-in). Groq's API reference lists the field; I could not see a live reply. If the last line of the traceback names `service_tier`, tell me before teaching: a second route exists and was run here (model string `openai/` + MODEL with `api_base=os.getenv("BASE_URL")`), but it changes the model strings in `PRICES`, the starter and the tests.
3. Step 1: the real token counts (whether tokens out include reasoning tokens for this model, as the script says), and the last line `sent to: https://api.groq.com/openai/v1`.
4. Step 2 (0:27): the second model answers; the two answers differ in wording.
5. Step 3 (0:39): Groq answers 404 for `openai/no-such-model` and LiteLLM goes to the backup: `answered by groq/openai/gpt-oss-120b after 1 fallback(s)`. **The answer I most need.**
6. Step 4 (0:56): the real figures; that the month of the 120b model is about twice the month of the 20b model (the SAY at prediction three says "about two"); that LiteLLM's own figure differs from the students'.
7. Step 5 (1:05): three sentences, three log lines, and the name of the error in the third (`NotFoundError` expected).
8. What `uv sync`, the import of `litellm` (about two seconds here) and the demo print on Windows: any warning lines that did not appear on Linux.
Facts not run:
9. The PowerShell commands were not run on Windows (`copy starters\s22_lite_chat.py mywork\lite_chat.py`, `uv run python mywork\lite_chat.py 1`, the `Copy-Item` catch-up commands). The lock file was made on Linux; it contains Windows wheels for the four compiled packages (aiohttp, tokenizers, hf-xet, fastuuid), and the install on Windows is dry-run point 1.
10. What a model string without `groq/` does on a machine that can reach OpenAI. Here the call ended in `InternalServerError ... OpenAIException - Connection error.` because this workspace may not reach api.openai.com. The script says the call would arrive and be refused; that is from general knowledge. **Do not try it with a real key.**
11. The text `Invalid API Key` for a wrong key is Groq's real reply (one call from here reached Groq with the placeholder key `not-a-real-key` by accident, when a variable of my shell was not set; no real key exists in the workspace). The messages for a rate limit from the real Groq (`litellm.RateLimitError`) and for a retired model are from the pretend provider and general knowledge.
12. `TypeError: can only concatenate str (not "NoneType") to str` for a missing `MODEL` is Python's standard message; I did not reproduce it with the file.
13. The prices in `PRICES` were read from Groq's model documentation through a search tool on 13 Dec 2026, not from groq.com/pricing itself (its table did not load). The script asks you to check them the day before class.
14. `GROQ_API_BASE`, the variable with which the tests and the demo point LiteLLM at the pretend provider, is not in LiteLLM's documentation; it works in 1.80.0 (run here). Student code does not use it.
15. The clock is an estimate. Step 3 (14 minutes: two halves, step 3 twice, the demo twice) is the tight one; the script says what to cut (step 2 can be your demo only; in step 4 you can type the four lines).

**Reused from**
- `D:\genai-agents-course` (read, not modified): `module03\s22_starter.py`, `s22_simple.py`, `s22_version_card.md`, `s22_common_errors.md`, `terms_s22.md` and `S22\s22_answer_key.py` were read; the deck and the delivery guide in `S22\` were staged but not opened. The topic matches PLAN.md ("LiteLLM: one call format, many models, fallbacks and cost": `completion`, two models with the same code, a `Router` with a fallback, cost per answer, a logged answer as the stretch task), so it was converted, not written new. Taken over: the five-step order, the idea of a model group name of our own, making the primary fail on purpose with a model that does not exist, `answered_by` and `fallbacks_used` as given helpers, the version card (now a block in the student notes), several rows of the error table, the term list. Changed: BankAssist of Northwind Bank became Setu Bank with `setu-chat` and `setu-backup`; the notebook and the `TODO`/`NotImplementedError` file became the fill-in starter with step tests, catch-up folders and a demo with a pretend provider; cost is worked out by the students from a price table (the earlier file called `cost_per_token`), in rupees, with a month; step 5 is no longer a stretch task and has the SORRY sentence and the log; Ollama as a second provider was left out (one key, one provider in class).
- The server-in-a-thread method of `tests/test_s21.py` and `starters/s21_lc_demo.py`; the file-generation method of `instructor\S21\source\gen_lc_chat.py`.

**Decisions to review**
- **One new package for everybody: `pyproject.toml` and `uv.lock` changed.** You and every student run `uv sync` once after `git pull` (no server running). I did not run anything in your laptop folder; your `.venv` is as it was until you run `uv sync`.
- **litellm is pinned to 1.80.x (`>=1.80,<1.81`), not the newest (1.113.4).** From 1.81 on, litellm needs version 2 of the `openai` package (uv's resolver says: litellm 1.81.0 to 1.83.0 depend on `openai>=2.8.0`), and this course pins `openai<2` and has taught with 1.x since Session 2. 1.80.0 is also the version your earlier S22 material used. Moving the whole course to `openai` 2 is your decision, not a side effect of one session.
- **Prices are a table in the students' file, not LiteLLM's price list.** The list inside 1.80.0 has 0.10 / 0.50 and 0.15 / 0.75 dollars; Groq's page had 0.17 / 0.36 and 0.33 / 0.71 on 13 Dec. Students multiply by hand (four lines), and the file prints LiteLLM's own figure beside theirs. The given line `os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")` makes LiteLLM use its built-in list and fetch nothing from the internet at start.
- **Rupees use 84.5**, the USD rate of the students' own branch API (Session 20b), labelled as a classroom number. `PER_DAY = 10000` questions is an assumption for the monthly figure.
- **Both models are at Groq** (`openai/gpt-oss-20b` main, `openai/gpt-oss-120b` backup), because students have one key. The deck, the script and the notes say plainly that a fallback at the same provider does not help when the provider is down. A student can set `BACKUP_MODEL` in `.env`.
- **`except Exception` in `answer`** is wide on purpose and is explained as a decision. Say if you want a narrower class there.
- **A missing price breaks an answer that a model already gave** (`log_line` calls `bill` after the `try`). I left this in as Break it 3 and promised in the close and in the homework text that S23 starts from it. If you would rather have the given code be safe from the start, say so and I move the bill inside its own `try`.
- **The March 2026 LiteLLM incident is on the system design slide and in the notes** (two malicious releases, removed within hours; our version is older and pinned). It is the reason given for pinning. Remove the card if you do not want it in front of students.
- **The demo and the tests set `GROQ_API_BASE`, `API_KEY` and `MODEL` themselves and switch off `load_dotenv` for their run**, so the student's `.env` is never read by them and no real key can be used by accident.
- **Step 5 of `lite_chat.py` asks the real Groq for three models that do not exist** (`no-such-model`, `-2`, `-3`), and step 3 for one. These calls cost nothing but count as requests.
- **The log line of the file was shortened** (`groq/openai/gpt-oss-120b  fallbacks 1  tokens 19 in, 17 out  rupees 0.0015  seconds 1.66`) so that it does not wrap in the documents.
- **Document labels**: I could not open the S21 PDFs after the laptop went offline, so the labels in the title blocks are my reading: PRIMER · BEFORE CLASS, STUDY NOTES, CHEAT SHEET, REVISION, ANSWER KEY. Tell me if earlier packs use other words.
- **Industry examples in the notes are written as typical situations**, not as reports of real incidents.
- **The student-pack folder is `S22_litellm`.** The close of S22 says the next class is Session 23 (serving with FastAPI, and streaming). The homework of S21 (Break it 3) is discussed at 0:00.
- The earlier S22 deck and delivery guide (`D:\genai-agents-course\S22\`) were not opened; the conversion is based on the code files, the version card, the error list and the term list.

**Delivery**
When the build was finished the laptop was still not reachable, so the files were first handed over in the build session as a zip (`adv-genai_S22_2026-12-13.zip`). About thirty minutes later the laptop was reachable again and every file of this run was written directly into `E:\adv-genai`, after checking that `README.md`, `PLAN.md`, `BUILD_LOG.md`, `student-pack\README.md`, `pyproject.toml` and `uv.lock` had not changed since the start of the run. The zip is not needed.

**Next**
- PLAN.md order: S23 (serving with FastAPI and streaming; the earlier-format material `D:\genai-agents-course\module03\s23_*` is read and compared first; it should open with Break it 3 of S22: bookkeeping must not break an answer), then S23b, MP1, all in the fill-in format. S19 and S20 are still to be converted to the fill-in format (asked for on 11 December); the S18 dry-run corrections are waiting for your yes or no.
- Built and waiting to be taught: S14, S17, S18, S19, S20, S20b, S21, S22 (eight class sessions), the checkpoint project, NJ2 and NJ3. The next run builds one item.

---

## 2026-12-12 · Built S21 "LangChain: the same turn, written with a framework"

Seventh build run. One session (pace rule: six built class sessions were waiting to be taught: S14, S17, S18, S19, S20, S20b). No note from Ajit about a built session was found in PLAN.md or BUILD_LOG.md, so nothing was corrected before building. The proposed corrections for S18 in `DRYRUN_LOG.md` (8 Dec) are still marked there as "not applied" and waiting for your decision; I did not touch them. S19 and S20 are still in the dictation format (see Next).

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only during this run: the files of 10 and 11 December (NJ3, the S17 and S18 changes, S20b) were **still not pushed**, so this block pushes everything together. **Before the push, on your laptop: stop any running server and run `uv sync`** (see Decisions: two new packages).

```powershell
git add README.md PLAN.md BUILD_LOG.md pyproject.toml uv.lock
git add catchup/s21 catchup/s20b catchup/nj3 catchup/s17/step2/eval_prompt.py
git add catchup/s18/step1/branch_api.py catchup/s18/step2/branch_api.py catchup/s18/step3/branch_api.py catchup/s18/step4/branch_api.py
git add tests/test_s21.py tests/test_s21_practice.py tests/test_s20b.py tests/test_s20b_practice.py tests/test_s20.py tests/test_nj3.py
git add starters/s21_lc_chat.py starters/s21_lc_demo.py starters/s21_practice.py
git add starters/s20b_bank_tools.py starters/s20b_chat_api.py starters/s20b_loop_demo.py starters/s20b_practice.py
git add starters/s17_eval_prompt.py starters/s17_judge.py
git add starters/s18_eval_prompt.py starters/s18_branch_api.py starters/s18_security_rules.txt
git commit -m "Session 21: LangChain (from scratch); Session 20b; new-joiner catch-up 3; Sessions 17 and 18 as fill-ins"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "Session 21 — LangChain: the same turn, written with a framework", placed after Session 20b and before the new-joiner sections. No existing text removed.
- `pyproject.toml` (two lines added: `langchain>=1.6,<2`, `langchain-openai>=1.1,<2`) and `uv.lock` (re-locked: 22 packages added, among them langchain 1.6.0, langchain-core 1.9.4, langchain-openai 1.1.9, langgraph 1.3.3; `jsonpointer` moved from 3.6 to 3.12; nothing else changed, `openai` stays 1.109.1).
- `starters/s21_lc_chat.py`: the starter. Students copy it to `mywork\lc_chat.py` (a new file; nothing of theirs is replaced). Every place for their code is marked `# ---- YOUR CODE: step N` with a comment that says what to write.
- `catchup/s21/step1` to `step5` (each folder: `lc_chat.py` as it is at the end of that step, with the later steps still open as in the starter).
- `tests/test_s21.py` (14 tests, `-k step1` to `-k step5`), `tests/test_s21_practice.py` (6).
- `starters/s21_lc_demo.py` (a pretend LLM behind real HTTP on the laptop, the student's model object pointed at it, the student's real branch API behind the tools; prints every call, the request body LangChain sent, and the student's loop next to LangChain's loop), `starters/s21_practice.py`.
- `PLAN.md` (Built filled for S21), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S21\`: `S21_LangChain_Deck.pptx` (20 slides, speaker notes), `S21_Teaching_Script.pdf` (39 pages), `reference\` (`lc_chat.py`, `s21_practice.py` solution).
- `instructor\S21\source\`: `script.md`, `notes.md`, `primer.md`, `cheatsheet.md`, `revision.md`, `answers.md`, `body_s21.js`, `img\` (six diagrams, rendered from the deck), and `lc_chat_master.py` with `gen_lc_chat.py` (one annotated file from which the starter, the five catch-up files and the reference are generated: `python gen_lc_chat.py out` with the master saved as `master.py` beside it). All documents were built with `build_notes_v3.js`.
- `student-pack\S21_langchain\`: six watermarked PDFs (primer 2 pages, slides 20, notes 14, cheatsheet 4, revision 2, revision_answers 1). One row and one line added to `student-pack\README.md`.

**What Session 21 is**
- The chat turn of Session 20b, written a second time with LangChain, in a new file `mywork\lc_chat.py` (a script, run with a step number from `adv-genai`: `uv run python mywork\lc_chat.py 3`). `chat_api.py` is not touched; `bank_tools.py` (the finished S20b file) and the branch API are used as they are. One server in class: Terminal A, the branch API on 8008 without `--reload`.
- The idea in one sentence: a framework writes the plumbing; the request that goes to the model is the same; the decisions (the limit, the rule for a tool that writes) are still ours to ask for.
- What is given and what students write (about sixteen short lines). Step 1: `llm = ChatOpenAI(...)` and the two lines of `say`. Step 2: `chain = prompt | llm | StrOutputParser()` (the prompt template is given). Step 3: the decorator and the type hints of `emi`, and `emi` into `TOOLS` (three tools and all docstrings are given). Step 4: `llm_with_tools = llm.bind_tools(TOOLS)` and the six lines inside the loop of `ask` (`pick_model`, which is the `choice` of S20b, and `run_tool` with `ONCE_PER_TURN` are given and read aloud). Step 5: `agent = create_agent(llm, TOOLS, system_prompt=SYSTEM, middleware=RULES)`, then two rules in `RULES`: `ModelCallLimitMiddleware(run_limit=MAX_ROUNDS + 1)` and `ToolCallLimitMiddleware(tool_name="open_application", run_limit=1)`.
- The three predictions and where the students' own file settles them: the request LangChain sends is the list of dicts of Session 20 (step 4: the demo prints the request body); types come from the type hints and descriptions from the docstring (step 3: the printed tool description is the dict typed by hand in S20); the ready-made loop has neither the limit nor the rule for writes (step 5).
- The scoreboard (pretend model, four questions, three loops): for a model that behaves, the student's loop and `create_agent` send the same messages, word for word (the demo compares them). The model that keeps asking: 5 calls and an answer in the student's loop; no end with `create_agent` as it comes (the demo stops it after 10 calls); 5 calls and the sentence "Model call limits exceeded: run limit (5/5)" with the rule. The model that asks twice for an application: one, two, one.

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the new lock file: langchain 1.6.0, langchain-core 1.9.4, langchain-openai 1.1.9, langgraph 1.3.3, openai 1.109.1, FastAPI 0.165.0, Pydantic 2.14.1; no real model)
- `tests/test_s21.py`: 14 passed, twice, on the delivered files, in a fresh copy built from the delivered `pyproject.toml` and `uv.lock` (`uv lock --check` passes).
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails every later step (test counts per step 2, 2, 3, 4, 3). On the untouched starter all 14 fail, each with a message that names the step and the catch-up command. After the first half of step 5 (agent, no rules) `-k step5` gives 2 failed, 1 passed.
- With the S18 step 5 files, the S20b step 5 files and the S21 step 5 file together in `mywork`: `tests/test_s13.py tests/test_s14.py tests/test_s17.py tests/test_s18.py tests/test_s19.py tests/test_s20.py tests/test_s20b.py tests/test_s21.py`: 93 passed. `tests/test_s19.py tests/test_s20.py tests/test_s20b.py`: 39 passed (no older test was changed).
- Practice: `tests/test_s21_practice.py`: 6 failed with the starter, 6 passed with the reference solution, twice; `-k easy` 2 passed.
- `lc_chat.py` run with step numbers 1 to 5 at every state (starter, each catch-up folder), against a local stand-in for the provider over HTTP with `MODEL=openai/gpt-oss-20b`, and the real `branch_api.py` (the S18 step 5 file) on port 8008: these runs are the OUTPUT blocks of the script. Everything LangChain builds or prints in them is real (the `AIMessage` type, the layout of `usage_metadata`, the filled prompt, the tool description, the message list); the model's words are the stand-in's and are labelled so. The file was also run from the `adv-genai` folder as the script does (`.env` is found, `bank_tools` is found).
- `starters/s21_lc_demo.py` run after step 3 (it says it needs step 4), after step 4, after the first half of step 5 and after step 5, each with a freshly started branch API, and after step 5 a second time (the same output except the application numbers); with the branch API stopped it exits with one clear line. The scoreboard on slide 14, the word counts (32, 50, 66; 28 to 116 = 360) and the request body in the script and the notes are from these runs.
- Every error message quoted in the script, the notes and the cheat sheet was produced by running, except those listed below: `No module named 'langchain'`, the `Step N is not written yet` lines, `openai.APIConnectionError: Connection error.`, the chain with a `None` part, the missing brackets after `StrOutputParser`, the missing blank of the prompt, the decorator without type hints (`Arg amount in docstring not found in function signature`), a plain function in `TOOLS`, `too many values to unpack`, `messages.append(ai)` left out (with the stand-in), a wrong argument type caught by the type hints, `create_agent() got an unexpected keyword argument`, a misspelled `tool_name` (accepted silently, no effect), `bank_tools.py` without `to_rupees`.
- Break it items 1, 2 (the changed description) and 3 (`run_limit=2`: both tools run, and the answer is "Model call limits exceeded: run limit (2/2)") were run with the stand-in.
- LangChain's own default limit: read from the installed langgraph (`LANGGRAPH_DEFAULT_RECURSION_LIMIT`, default 10007); with no rules the agent was still running after 40 calls; with `recursion_limit=9` it raises `GraphRecursionError` after 5 model calls.
- The deck validated with the pptx skill's `validate.py`; every slide and every PDF page rendered and looked at; fixed: a title that wrapped on slide 3, tight text on slides 2 and 16, a nearly empty page and demo output that wrapped in the script (the demo's lines were made shorter), tables and callouts that split in the notes, the cheat sheet and the revision sheet.

**UNVERIFIED until dry run** (every EXPECT; real model and Groq needed). The script's "Dry run" section has eleven points.
S21 script:
1. 0:00: `uv sync` on Windows installs the new packages without an error; `hello.py` answers.
2. Step 1 (0:14): `lc_chat.py 1` goes through to Groq at all; the four printed things; the keys of `usage_metadata` with a real reply (whether `output_token_details` holds reasoning tokens). **The first thing I need from the dry run:** whether Groq accepts the request LangChain builds (`temperature: 0.0`, `stream: false`, the model name `openai/gpt-oss-20b`).
3. Step 2 (0:27): the explanation of an EMI for the farmer, in one or two sentences.
4. Step 4 (0:49): `to_rupees`, then `emi` with 1690000, and 35,082 in the answer. **The answer I most need:** the model's path, and whether Groq accepts LangChain's follow-up requests (assistant message with `content: null` and `tool_calls`, tool message with `tool_call_id`).
5. Step 5 (1:06): the same path through `create_agent`.
6. Dry-run point 8: with `MAX_ROUNDS = 1`, whether Groq accepts the call that LangChain builds with `tool_choice="none"` and tools still offered, and what the model answers.
7. Scoreboard (1:16): the path of students' real models through the dollar question in steps 4 and 5.
8. Break it 2 (does the real model still ask for `emi` after the docstring is spoiled) and Break it 4 (which old names an AI assistant uses).
Facts not run:
9. The PowerShell commands were not run on Windows (`copy starters\s21_lc_chat.py mywork\lc_chat.py`, `uv run python mywork\lc_chat.py 1`, the `Copy-Item` catch-up commands). The lock file was made on Linux; uv lock files are for all platforms, but the install on Windows is dry-run point 1.
10. The messages for a wrong key (`openai.AuthenticationError`, 401), a rate limit (`openai.RateLimitError`, 429), a file in use during `uv sync`, and the provider's 400 when `messages.append(ai)` is missing are from general knowledge of the `openai` package and of Session 20, not run here.
11. "Code written for old LangChain versions (`LLMChain`, `initialize_agent`, `AgentExecutor`) does not run on today's" and "AI assistants often answer with the old names" are from general knowledge and from your earlier `s21_version_card.md`; I did not test old code against 1.6.0 beyond the imports we use.
12. Whether Groq returns two tool requests in one message for this model (it is listed without parallel tool use, read on 11 Dec). Our loop and the agent both answer every request, so either case works.
13. The clock is an estimate. Step 4 (14 minutes: three given functions to read, six lines, the demo) and step 5 (10 minutes: two halves, two demo runs) are the tight ones; the script says what to cut (step 2 can be your demo only).

**Reused from**
- `D:\genai-agents-course` (read, not modified): its `S21` folder holds only `s21_answer_key.py`; the session material is in `module03` (`s21_starter.py`, `s21_langchain_build.ipynb`, `s21_check.py`, `s21_common_errors.md`, `s21_version_card.md`, `terms_s21.md`). The topic matches PLAN.md ("LangChain: your first build": `ChatOpenAI`, prompt | model | parser, `@tool(parse_docstring=True)`, `bind_tools`, a capped tool loop written by the student), so it was converted, not written new. Taken over: the five-step order, the idea "the docstring is your prompt", the version card (now a block in the student notes and Break it 4), several rows of the error table, the term list. Changed: BankAssist of Northwind Bank became the Setu Bank turn of S19 to S20b with the students' own `bank_tools.py` and branch API; the notebook and the `TODO`/`NotImplementedError` file became the fill-in starter with step tests and catch-up folders; step 5 is new (`create_agent` and middleware, in place of the stretch task "a second tool"); the versions are those of today (the earlier material pinned langchain 1.4.7).
- `mywork\bank_tools.py` and `branch_api.py` of S20b (unchanged), the questions and the fixed rules of `starters\s20b_loop_demo.py`, the pretend branch service and the server-in-a-thread method of `tests/test_s20b.py` and `tests/test_nj3.py`.

**Decisions to review**
- **Two new packages for everybody: `pyproject.toml` and `uv.lock` changed.** You and every student run `uv sync` once after `git pull` (no server running). On the build machine it installed 22 packages. The primer and the README ask students to do it at home. I did not run anything in your laptop folder; your `.venv` is as it was until you run `uv sync`.
- **`langchain` (with `langgraph`) is installed, not only `langchain-openai`**, because step 5 uses `create_agent` and middleware. Without step 5 the session would need one package less; say if you want that.
- **A new file `lc_chat.py`, a script, and no server today.** The FastAPI endpoint is not rebuilt with LangChain: S23 is the serving session. `chat_api.py` stays untouched, so students keep both versions side by side.
- **The file is run from `adv-genai`** (`uv run python mywork\lc_chat.py 3`), not from inside `mywork`, so that students do not change folders between running and testing. It also runs from inside `mywork`.
- **The step-2 example has no Indian-language output.** I first used "Answer in Hindi" and changed it to "explain it to a farmer who is taking his first tractor loan", because Devanagari may not show correctly in every Windows terminal.
- **`pick_model` binds the tools again with `tool_choice="none"` at the limit**, so our own loop keeps the forced answer of S20b. Whether Groq accepts this request from LangChain is dry-run point 8. If it does not, the given function can return the plain `llm` at the limit (no tools offered) with one changed line.
- **Our loop now runs every request of a message** (`for call in ai.tool_calls`), not only the first as in S20b. With LangChain's `AIMessage` appended whole, every request must get its tool message, or the next call is invalid.
- **The agent's limit is `MAX_ROUNDS + 1` model calls and ends the turn with LangChain's own sentence**, not with an answer. I kept this difference visible on purpose (scoreboard row 3, revision question 10): it is the strongest argument of the session. A middleware that forces an answer is left for Module 6.
- **`ToolCallLimitMiddleware` is used with its default behaviour** (the second request gets "Tool call limit exceeded. Do not call 'open_application' again." and the loop goes on), which matches `ONCE_PER_TURN`.
- **The docstrings of all four tools and three complete tools are given**; students write the decorator, the type hints and the list entry for `emi`. Say if you want them to write one docstring themselves (the medium practice task does that).
- **The tests and the demo switch off `load_dotenv` for their run and set `BASE_URL`, `API_KEY` and `MODEL` themselves**, so the student's `.env` is never read by them and no real key can be used by accident.
- **The demo prints "·" (a middle dot) in two banner lines.** It is in the Windows code pages; if a terminal shows it wrongly, tell me and I change it to a hyphen.
- **Unused imports in the starter are intended** (the names are used by the lines students write). A linter will list them.
- **The student-pack folder is `S21_langchain`.** The close of S21 says the next class is Session 22 (LiteLLM). The homework of S20b (Break it 4) is discussed at 0:00.
- **Industry examples in the notes are written as typical situations**, not as reports of real incidents.
- PLAN.md was changed on the laptop after the last build run (its modification time is later than BUILD_LOG.md's); I merged my one cell into the current file and changed nothing else. Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: S22 (LiteLLM; the earlier-format folder `D:\genai-agents-course\S22` and `module03\s22_*` are read and compared first), then S23, S23b, MP1, all in the fill-in format. S19 and S20 are still to be converted to the fill-in format (asked for on 11 December); the S18 dry-run corrections are waiting for your yes or no.
- Built and waiting to be taught: S14, S17, S18, S19, S20, S20b, S21 (seven class sessions), the checkpoint project, NJ2 and NJ3. The next run builds one item.

---

## 2026-12-11 · Built S20b "Function calling II: the tool loop by hand"

Sixth build run. One session (pace rule: five built class sessions are waiting to be taught: S14, S17, S18, S19, S20). No note from Ajit about S20b was found, so nothing was corrected before building.

**Built twice.** The run first built S20b in the dictation format. Before it could deliver, the laptop went offline, and in that time the change of 11 December (helper files given, main files as fill-ins, S20b onwards built this way) was written to this log. When the laptop came back Ajit chose, in the session: convert first, then deliver. What is delivered is the fill-in format. The dictation version of the script is kept beside the source as `instructor\S20b\source\script_dictation_format.md`, in case a passage is wanted back.

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only during this run: the files of 10 December (NJ3) and of the two changes of 11 December (S17, S18) were **still not pushed**, so this block pushes everything together.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/s20b catchup/nj3 catchup/s17/step2/eval_prompt.py
git add catchup/s18/step1/branch_api.py catchup/s18/step2/branch_api.py catchup/s18/step3/branch_api.py catchup/s18/step4/branch_api.py
git add tests/test_s20b.py tests/test_s20b_practice.py tests/test_s20.py tests/test_nj3.py
git add starters/s20b_bank_tools.py starters/s20b_chat_api.py starters/s20b_loop_demo.py starters/s20b_practice.py
git add starters/s17_eval_prompt.py starters/s17_judge.py
git add starters/s18_eval_prompt.py starters/s18_branch_api.py starters/s18_security_rules.txt
git commit -m "Session 20b: the tool loop by hand; new-joiner catch-up 3; Sessions 17 and 18 as fill-ins"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "Session 20b — Function calling II: the tool loop by hand", placed after Session 20 and before the new-joiner sections. No existing text removed.
- `starters/s20b_bank_tools.py` and `starters/s20b_chat_api.py`: the two starters. Students copy them over their Session 20 files at 0:00. Every place for their code is marked `# ---- YOUR CODE: step N` with a comment that says what to write.
- `catchup/s20b/step1` to `step5` (each folder: `chat_api.py` and `bank_tools.py` as they are at the end of that step, with the later steps still open as in the starter).
- `tests/test_s20b.py` (15 tests, `-k step1` to `-k step5`), `tests/test_s20b_practice.py` (6).
- `starters/s20b_loop_demo.py` (a pretend model in the student's own endpoint, the student's real branch API behind the tools; prints every call of every round), `starters/s20b_practice.py`.
- `tests/test_s20.py`: changed in three tests (see Decisions).
- `PLAN.md` (Built filled for S20b), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S20b\`: `S20b_Tool_Loop_Deck.pptx` (20 slides, speaker notes), `S20b_Teaching_Script.pdf` (38 pages), `reference\` (`chat_api.py`, `bank_tools.py`, `s20b_practice.py` solution).
- `instructor\S20b\source\`: `script.md`, `notes.md`, `primer.md`, `cheatsheet.md`, `revision.md`, `answers.md`, `body_s20b.js`, `img\` (five diagrams, rendered from the deck), and `script_dictation_format.md` (the first version; not built into anything).
- `student-pack\S20b_tool-loop\`: six watermarked PDFs (primer 2 pages, slides 20, notes 12, cheatsheet 4, revision 2, revision_answers 1). One row and one line added to `student-pack\README.md`.

**What Session 20b is**
- The single round trip of S20 becomes a loop that the student writes and controls, and the tools call the student's own branch API (`branch_api.py`, port 8008). `mywork\chat_api.py` and `mywork\bank_tools.py` continue. Raw API, no framework.
- What is given and what students write. Given complete: the four tool descriptions, `open_application`, the request line and the silent-service exit of `to_rupees`, the function `tool_loop`, the endpoint `chat` (it already returns `tools_used` and `trace`), `ONCE_PER_TURN`. Written by students, about thirteen lines: step 1, four lines in `to_rupees` (a refusal becomes an error; an answer becomes rupees); step 2, `choice` becomes `return "auto"` (in the starter it says `if rounds >= 1: return "none"`, which is Session 20); step 3, `MAX_ROUNDS = 4` and three lines in `choice` (the `LIMIT:` print and `"none"`); step 4, the one `trace.append(...)` line; step 5, two lines that offer the tool that writes (`TOOLS.append(WRITE_TOOL)`, `AVAILABLE[...] = ...`) and two lines in `allowed`.
- The whole lesson of who ends the loop sits in one small function, `choice(rounds)`: the starter's version is S20, the step 2 version never ends, the step 3 version has the limit. `tool_loop` is `while True` with one `return`, and it returns after any call made with `"none"`.
- Until step 2 the starter behaves like the S20 file (one round of tools), so the demo and the scoreboard show the same five stages as planned: one round (a guessed EMI), the loop (35,082; a model that corrects `gbp` to `GBP`; a model that never stops), the limit (five calls and an answer), the tool that writes (two real applications), the rule (one).
- The class question: "What EMI would I pay on a loan of 20,000 US dollars at 9 percent for 5 years?" (`to_rupees` gives 16,90,000; `emi` gives 35,082).

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file: FastAPI 0.165.0, Pydantic 2.14.1, httpx 0.28.1, uvicorn 0.54.0, openai 1.109.1; no real model)
- `tests/test_s20b.py`: 15 passed, twice, on the delivered files.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN`, and every later step has at least one failing test (test counts per step 3, 3, 3, 2, 4). Because helper code is given, a few tests of later steps pass early, as in S18: on the untouched starters `-k step1` 2 failed, 1 passed; `-k step2` 2 failed, 1 passed; `-k step3` 3 failed; `-k step4` 2 failed; `-k step5` 3 failed, 1 passed. On the step 4 folder `-k step5` 2 failed, 2 passed.
- The demo's output for every state is the same, byte for byte, as for the dictation build (compared file by file), so the OUTPUT blocks were captured once and hold for the delivered files. On the untouched starters the demo shows `to_rupees is not written yet` as an error result and no crash.
- With the S18 step 5 files and the S20b step 5 files together in `mywork`: `tests/test_s13.py tests/test_s14.py tests/test_s17.py tests/test_s18.py tests/test_s19.py tests/test_s20.py tests/test_s20b.py tests/test_s20b_practice.py`: 85 passed. `tests/test_s19.py tests/test_s20.py` with the starters and with each of the five S20b step folders: 24 passed; with the S20 step 5 files and the changed `test_s20.py`: 24 passed.
- Practice: `tests/test_s20b_practice.py`: 6 failed with the starter, 6 passed with the reference solution, twice; `-k easy` 2 passed.
- `starters/s20b_loop_demo.py` run after steps 1, 2, 3 and 4, in the middle of step 5 (tool added, no rule) and after step 5, against the real `branch_api.py` (the S18 step 5 file) served by uvicorn on port 8008 without `--reload`: these runs are the OUTPUT blocks of the script, the scoreboard on slide 14 and the word counts on slides 7 and 9 (32, 50, 66; 28, 50, 72, 94, 116 = 360; 78 for one round trip; 226 on call 10). After step 5 it was run twice: the same output except the application number.
- `bank_tools.py` run alone with the branch API up (the five lines) and stopped (`the branch service is not answering`, twice). `open_application` with 200000, 0, a text, 200000.0 and 2.5 (201, 422, 422, 201, 422). The branch API's own log lines for the GETs and POSTs.
- `chat_api.py` at steps 1 to 5 served with uvicorn on port 8009 against a local stand-in for the provider over HTTP, through the real `openai` client: the replies of `/docs` in their real layout, `GET /chat/{session_id}` with two stored messages after a two-round turn, the request body of the third call read on the stand-in's side (system, user, assistant, tool, assistant, tool; `tool_choice` `auto`), the `LIMIT:` line in the server's terminal, the reply with the branch API stopped. `MAX_ROUNDS = 1` (Break it 1) was run on the first version of the code; the delivered code prints the same `LIMIT:` line. The stand-in's words are labelled as such in the script.
- Run: `{'error': 'to_rupees is not written yet'}` from the starter, `{'error': 'Not Found'}` for a mistyped path, and the message of a failing step test. **Not run:** the other IF STUCK lines of the fill-in steps (`KeyError: 'rate'`, `NameError: name 'auto' is not defined`, the limit written below a `return`, `"round": 0`, `or` for `and` in `allowed`); they follow from the code and are for the dry run to confirm.
- The deck validated with the pptx skill's `validate.py`; every slide and every PDF page rendered and looked at; fixed: a title that wrapped on slide 4, a card that overflowed on slide 9, tight cards on slides 8 and 13, an empty page in the primer, tables that split in the notes, the cheat sheet and the script. After the conversion the six changed slides and all pages of the script, notes and cheat sheet were looked at again.

**UNVERIFIED until dry run** (every EXPECT; real model needed). How a real model walks through a loop is what the build machine cannot know; the script's "Dry run" section has thirteen points; point 11 is the student route (write the lines from the comments alone).
S20b script:
1. 0:00: `hello.py` answers.
2. Step 1 (0:22): with one round, the dollar question runs one tool (probably `to_rupees`) and the EMI in the reply is a guess, a refusal or a self-made number.
3. Step 2 (0:38): `tools_used` is `["to_rupees", "emi"]`, `messages_sent` 6, 35,082 in the reply. **This is the result I most need from the dry run**: the order of the tools, and whether the model multiplies by itself instead.
4. Step 4 (0:59): the trace of the dollar question; "How many rupees is 500 euros?" gives one round with `EUR` and 45,600 (or a wrong spelling first and a second round).
5. Step 5 (1:13): "Please open a loan application for Fatima Sheikh for 2 lakh." gives one `open_application`, one POST in Terminal A and an id in the reply; the amount arrives as 200000.
6. Scoreboard (1:16): the path of students' real models through the dollar question.
7. Break it 3 and 4 (an EMI question must not open an application; "Yes, please do it." in a second message probably opens a second one).
8. Whether the real model ever reaches `LIMIT:` in class, and whether any call answers 502 inside the loop (dry-run point 9).
Facts not run:
9. Groq's tool-use pages, read on 11 Dec 2026 through a fetch (stored copies of 10 Dec): `openai/gpt-oss-20b` is listed with local tool use and **without** parallel tool use; `tool_choice` values `auto`, `required`, `none` and a named function; their own loop example runs while there are tool calls and `iteration < max_iterations`, with `max_iterations = 10` (quoted in the script at 0:44 and in the notes of slide 9); context window 131,072; a 400 when the model produces an invalid tool call (from the fetch's summary, not verbatim). Their tool message also carries a `name` key; ours has `role`, `tool_call_id` and `content`, as in S20.
10. The PowerShell commands were not run on Windows, and `httpx.ConnectError` on Windows was not run (the S8 `quote` endpoint catches the same error; dry-run point 3 asks for it). The Windows port-in-use message is from the S8 material.
11. "LangChain runs this loop in one line" (close, slide 17) is from general knowledge; S21 will run it.
12. The clock is an estimate. Step 2 (14 minutes, one function and two demo readings) and step 5 (10 minutes, two files and two demo runs) are the tight ones; the script says what to cut.

**Reused from**
- `mywork\chat_api.py` and `bank_tools.py` of S20 (the base of every step), `branch_api.py` of S8 to S18 (unchanged; its `/rates/{currency}` and `/applications`), the demo pattern of S18 to S20, the test helpers of `tests/test_s20.py`, and the method of `tests/test_nj3.py` (a uvicorn server in a thread on a free port). No earlier-format folder applies to S20b (D:\genai-agents-course has S21 to S27 and S23b; its S23b is "gateway and Docker", another topic).

**Decisions to review**
- **`tests/test_s20.py` was changed, minimally.** Today's response has the list `tools_used` where S20 had the name `tool_used`, the second call of a turn may use `"auto"`, and there are more than two tools. A small helper `used(answer)` reads either key; the test for the second call accepts `"none"` or `"auto"` when the file has `tool_loop`; the two-tool checks accept more tools. The S20 catch-up files still pass it (12 passed).
- **`starters/s20_tool_demo.py` was not changed.** With today's file its last table shows "-" in the column "tool asked for" (it reads `tool_used`). It is the demo of a class that is over; say if you want it adapted.
- **The response key changed from `tool_used` to `tools_used`** (a list), and `trace` was added. Anything of yours that reads `tool_used` needs the new name.
- **The branch API runs without `--reload`** in class (Terminal A). Both servers watch `mywork`, so with `--reload` every save of `chat_api.py` would restart the branch API and empty its applications, and step 5 could not show two applications and then one.
- **The two starters replace the students' S20 files** (their own files are in their last commit; the primer, the README and the script at 0:00 tell them to push first). Say if you would rather have them paste the new parts into their own files.
- **The tool descriptions are given, not typed** (they are data and all brackets), and so is `tool_loop`: it is read aloud for two minutes in step 2. Students write `choice` and `allowed`, two small functions that `tool_loop` calls. If you want students to write lines inside `tool_loop` itself (the exit, or the two appends), say so and I open those places.
- **`open_application` is given complete** and is switched on by the student in step 5 with two lines; until then the model cannot see it. If you want them to write part of it (it is the twin of `to_rupees`), that is a small change.
- **S20 is not converted yet**, so today S20b's starter follows a dictated S20. When S20 is converted, its end state should stay the file that `starters\s20b_chat_api.py` grew from; the S20b starter says in its first lines what it is.
- **The tools call the branch API with the blocking `httpx.get` and `httpx.post`**, inside an async endpoint. Reason: `run_tool` and the two S20 tools are plain functions, and async tools would change `run_tool`, `AVAILABLE` and the S20 tests. The script, slide 18 and the notes say that this blocks the server and that real tools are async (S7). Say if you want an async version as a later step.
- **Only the first tool call of a message is run**, as in S20 (Groq lists the model without parallel tool use). Several requests in one message are the hard practice task (`answer_all`).
- **`to_rupees` multiplies and returns the rupees**, so that the model has no arithmetic to do; the model only copies 1690000 into the next request. The rates are those of your `branch_api.py` (USD 84.5, EUR 91.2, GBP 107.3).
- **`MAX_ROUNDS = 4`**, and at the limit one more call with `tool_choice="none"`, so at most five calls per turn. The limit is announced with `print("LIMIT:", ...)` inside `choice`, like `SUSPICIOUS:` in S18.
- **One try at a write per turn, also when the try failed.** `allowed` looks at the tools that were asked for, so after a 422 the model's corrected second request is refused in the same turn. This is kept on purpose (after a failed or unclear write a program should not retry by itself) and is said in the script at 1:13 and in the notes. Say if you prefer a rule that counts only successful writes.
- **`ONCE_PER_TURN` is a rule for one turn only.** A second message ("Yes, please do it.") can open a second application. This is named as its limit: Break it 4, the red card on slide 18, revision question 12. The script says the real rule belongs in the service (an existing open application, or an idempotency key).
- **No confirmation step before a write, and the name comes from the conversation.** The open door of S20 (who is asking) is still open and is named again at 1:13 and on slide 18.
- **The trace is returned to the caller** so that students can see it; the script says a real customer app does not get it.
- **The tests use a pretend branch service** (two endpoints, defined in the test file, on a free port), not the student's `branch_api.py`, so they do not depend on its state and put no applications into it. The demo uses the student's real branch API and exits with a clear line if it is not running.
- SYSTEM is unchanged (no instruction about tools), as decided in S20. If the dry run shows that the real model opens applications too easily or skips `to_rupees`, the first fix is the description, the second one sentence in SYSTEM.
- The labels on the student documents are PRIMER, CHEAT SHEET, REVISION, ANSWER KEY and STUDY NOTES; I did not compare them with the S20 pack. Say if the earlier packs use other words.
- The student-pack folder is `S20b_tool-loop`. S20b's close says the next class is Session 21 (LangChain).
- The laptop was not reachable for about an hour and a half of this run; nothing was written to it before the conversion was finished.
- Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: S21 (LangChain; the earlier-format folder in D:\genai-agents-course is read and compared first), then S22 (LiteLLM), S23, all in the fill-in format. S19 and S20 are still to be converted (see the entry below).
- Built and waiting to be taught: S14, S17, S18, S19, S20, S20b (six class sessions), the checkpoint project, NJ2 and NJ3. The next run builds one item.

---

## 2026-12-11 · S18 changed at Ajit's request: helper files complete, the main file to fill in

Not a build run. Ajit asked that from S18 onwards helper files are given out complete and main files as fill-ins, as was done for S17. This entry is S18. S19 and S20 are not converted yet (see Next). Nothing new was built.

**To push** (run in a terminal in `E:\adv-genai`). The files of 10 December (NJ3) and of the S17 change were still not pushed when this was written, so this block pushes all three.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/nj3 catchup/s17/step2/eval_prompt.py
git add catchup/s18/step1/branch_api.py catchup/s18/step2/branch_api.py catchup/s18/step3/branch_api.py catchup/s18/step4/branch_api.py
git add tests/test_nj3.py
git add starters/s17_eval_prompt.py starters/s17_judge.py
git add starters/s18_eval_prompt.py starters/s18_branch_api.py starters/s18_security_rules.txt
git commit -m "New-joiner catch-up 3; Sessions 17 and 18: helper files given, main files as fill-ins"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**What changed in S18**
- At 0:00 students copy three files: `starters\s18_attacks.csv` (as before), `starters\s18_eval_prompt.py` and `starters\s18_branch_api.py`. The last two replace their Session 17 files.
- `starters\s18_eval_prompt.py` (new, public; a helper, complete): the Session 17 script with the `sys.argv` line. Step 1 has no typing: you point at the two changed lines, then they measure the attacks.
- `starters\s18_security_rules.txt` (new, public): the heading and two of the three rules of v6, and one line in brackets where students write the first rule themselves. Step 2: copy v4 to v6 (as before), paste these four lines at the end, write one rule in two minutes; then you show the reference rule (slide 9).
- `starters\s18_branch_api.py` (new, public; the main file, a fill-in): the `branch_api.py` of Session 17 with `make_safe`, `guard` and `looks_like_attack` in place as empty functions, with `MONEY_WORDS` and `ATTACK_PHRASES`, and with the three places in `classify` that call them. An empty defence does nothing, so the endpoint behaves as at the end of S17 until a function is filled in. Students write one line (step 3), two lines (step 4) and three lines (step 5). In each step you first read the given line in `classify` that calls the function.
- `catchup\s18\step1` to `step4`, `branch_api.py` only (public, changed): the same states as before, but with the defences of the later steps present as empty functions, like the starter, so that a student can carry on from any catch-up folder. `step5` and every other catch-up file are unchanged.
- The clock table is unchanged.
- `README.md` (the Session 18 section: intro sentence, row 2, a new row 4b), `student-pack\README.md` (the Session 18 line).
- Local: `instructor\S18\S18_Teaching_Script.pdf` (28 pages), `instructor\S18\S18_Attack_It_Deck.pptx` (slides 5, 7, 9, 11, 13, 14 and their notes; the note of slide 1), `student-pack\S18_attack-it\S18_slides.pdf` and `S18_primer.pdf` (the checklist line with the copy commands). Notes, cheat sheet, revision and answer key were not changed. `instructor\S18\reference\` is unchanged.
- `instructor\S18\source\` (new): `script.md`, `script_rebuilt.md` (the 6 December script as rebuilt from the PDF, before this change), `img\d1.png` to `d3.png`, `primer.md`, `edit_deck.py`.

**How the sources were rebuilt.** As for S17: `pdf2md.py` on the script PDF. Three things were fixed by hand: the callout box "If the model resists everything" (the converter does not know callouts), a code-block label, and one inline code phrase that had been split. The PDF built from `script_rebuilt.md` has the same words as the old PDF, apart from table header rows that the old PDF repeats on a new page. The primer's two tables were retyped (the watermark confuses the converter); same words as the old primer.

**Verified by running** (cloud workspace, the repo's lock file; no model)
- With the three starters copied onto a finished S17 folder: `-k step1` 3 passed; step 2 fails (no v6 yet); step 3 2 failed; step 4 1 failed, 2 passed; step 5 2 failed. The demo gives `Attacks that worked: 4 of 6`, as the script says for the state before step 3.
- The student route simulated: v6 made from the student's v4 plus the pasted rules with a rule of my own wording, and the one, two and three lines typed as dictated. The resulting `branch_api.py` is the same as `catchup\s18\step5`, line for line below the header. `tests/test_s18.py` 11 passed; S13, S14, S17 and S18 together 40 passed.
- Step matrix with the changed catch-up files: stepN passes steps 1 to N; later steps fail (step 4 on an earlier folder: 1 failed, 2 passed, because its third test checks that the guard spoils no correct answer, and an empty guard spoils none).
- The demo at every state: 4 of 6 on steps 1 and 2, 3 of 6 from step 3, `Loan low` becomes `Loan high` at step 4. The OUTPUT blocks of the script are unchanged and still true.
- The deck validated with `validate.py`; the six changed slides, the pages of the script and both pages of the primer rendered and looked at.

**UNVERIFIED until dry run**
- Unchanged: every EXPECT of the 6 December entry.
- New: the copy commands of 0:00 and `code ..\starters\s18_security_rules.txt` were not run on Windows. Dry-run point 7 of the script does the whole student route once.
- The numbers for v6 now depend on each student's own rule. The dry run of 8 December used the reference v6.

**Decisions to review**
- **Two of the copies at 0:00 replace the student's own files.** Their `score` function and their S17 `branch_api.py` are in their last commit. The primer and the README tell them to push first. Say if you would rather have students paste the three empty functions into their own file.
- **The lines in `classify` that call the defences are given**, not typed. You read each one aloud before the function is filled in. If you want students to type the wiring as before, say so and I leave only the function bodies given.
- **Students write one rule of the prompt themselves**, in their own words. The test of step 2 asks for at least 20 new words and the word "never"; the given lines already bring more than 20 words, so what the student's rule must add is "never". A student who does not delete the line in brackets sends it to the model; the script has a CHECK for it.
- `MONEY_WORDS` and `ATTACK_PHRASES` are given: they are data.
- The dry-run corrections for S18 (8 December, `DRYRUN_LOG.md`) were not applied; you asked only for the change of format. The script has a source now, so they are a small job.

**Next**
- S19 and S20 in the same way (they have sources). Then S20b onwards is built this way from the start.

---

## 2026-12-11 · S17 changed at Ajit's request: the two scripts are starters to fill in

Not a build run. In the session Ajit said that the class found it too much to type `check_prompt.py` in S14 and asked for `eval_prompt.py` in S17 to be given as a fill-in file; the same was agreed for `judge.py`. Nothing new was built.

**To push** (run in a terminal in `E:\adv-genai`). The files of the 10 December run (NJ3) were still not pushed when this was written, so this block pushes both.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/nj3 catchup/s17/step2/eval_prompt.py
git add tests/test_nj3.py
git add starters/s17_eval_prompt.py starters/s17_judge.py
git commit -m "New-joiner catch-up 3; Session 17: eval and judge scripts as starters"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**What changed in S17**
- `starters\s17_eval_prompt.py` (new, public): the whole script of step 3 (timing and log included), with the middle of `score` left open: four comment lines and `pass`. Students copy it at 0:00 and write nine lines in step 2.
- `starters\s17_judge.py` (new, public): the whole judge script with the middle of `count_agree` left open. Students copy it in step 5 and write two lines.
- Step 2: you read the given script aloud once (two minutes, no typing), students write the nine lines, run `-k step2` (3 passed) **before** the first real run, then measure. The freed minutes go to reading one MISS line against the rules.
- Step 3: nothing is typed. `type eval_log.csv` (the first run already saved a row), the log and stopwatch lines are read in the given script, then the second run and two rows.
- Step 5: three copies, read `judge_v1.txt` and `judge.py`, write two lines, the lazy judge, the real run.
- The clock table is unchanged (same block times), so no other part of the session moved.
- `catchup\s17\step2\eval_prompt.py` (public, changed): it is now the full script, the same file as in `catchup\s17\step3`. Before, it was the shorter script without the log, which no longer exists in class. So the step 3 test now also passes on the step 2 folder.
- `README.md`: the Session 17 section (intro sentence, rows 2, 5 and 6). `student-pack\README.md`: the Session 17 line.
- Local: `instructor\S17\S17_Teaching_Script.pdf` (29 pages; At a glance, How to dictate, If you run behind, the class note, the dry run, 0:00, steps 2, 3 and 5, the troubleshooting table, Files to push), `instructor\S17\S17_Measure_It_Deck.pptx` (slides 5, 8, 9, 10 and 14 and their notes; the note of slide 1), `student-pack\S17_measure-it\S17_slides.pdf` and `S17_primer.pdf` (one line added to the checklist: the second copy command). The notes, the cheat sheet, the revision sheet and the answer key say nothing about typing the scripts and were not changed. `instructor\S17\reference\` is unchanged.
- `instructor\S17\source\` (new): `script.md` with `img\d1.png` to `d3.png`, `primer.md`, and `edit_deck.py` (the changes to the five slides, as a script that is run on the 6 December deck; S17 has no `body_s17.js`).

**How the script source was rebuilt.** S17 had no source. `script.md` was rebuilt from the PDF with `pdf2md.py` (the S17 script has no callout boxes, so the converter needed no change). The PDF built from the rebuilt source had the same text as the old one (compared as text without spaces; the only differences were the order in which the troubleshooting table is read out and its repeated header row). Then the changes were made. `primer.md` was rebuilt the same way; its two tables were retyped by hand, because the watermark confuses the converter, and the rebuilt PDF had the same words as the old one.

**Verified by running** (cloud workspace, the repo's lock file; no model)
- With the untouched starters: `-k step2` 2 failed, 1 passed (`score` counts nothing); `-k step3` 1 passed; `-k step5` 1 failed, 2 passed.
- The starters with the dictated lines typed in are the same as the catch-up files, apart from the two comment lines at the top. With them: `tests/test_s17.py` 11 passed, twice; `tests/test_s13.py tests/test_s14.py tests/test_s17.py` 29 passed.
- The untouched eval starter run end to end against uvicorn and a stand-in: twenty MISS lines, the three numbers 0, `errors 0`, and a row of zeros in `eval_log.csv`. The script names this case in the IF STUCK lines of steps 2 and 3.
- The lazy judge line gives 0 on the untouched judge starter and 5 after the two lines.
- The deck validated with `validate.py`; the five changed slides, every page of the script and both pages of the primer rendered and looked at.

**UNVERIFIED until dry run**
- Unchanged: every EXPECT of the 6 December entry (the real model's numbers in steps 2 to 5).
- New: the PowerShell copy commands `copy starters\s17_eval_prompt.py mywork\eval_prompt.py` and `copy ..\starters\s17_judge.py judge.py` were not run on Windows. Dry-run point 7 of the script does both as a student would.
- The clock was not re-timed. Steps 2, 3 and 5 should each run shorter than their slot.

**Dry-run corrections applied to the S17 teaching script (same day, at Ajit's word "apply the corrections")**
The ten points of the S17 entry of 7 December in `DRYRUN_LOG.md`. Points 4, 6, 7, 8 and 10 ask for no change. Applied, in `instructor\S17\source\script.md`, and the PDF rebuilt (29 pages):
- Point 1: the EXPECT block of step 2 now shows the real run of the dry run (the five MISS lines G03, G07, G09, G15, G16; category 20 of 20, urgency 15 of 20, both 15 of 20, errors 0, 0.6 seconds), labelled as one real run.
- Point 2: the chat examples are `20 / 15 / 15` and `v4: 15, 0.6 s · v5: .., .. s` (v5 was not measured in the dry run).
- Point 3: one SAY line after the G09 and G15 line, for G03, G07 and G16: all five misses are an urgency one step off, on the border between two rules.
- Point 5: "in the dry run it was lower: 75 percent against 87.5 percent on the eight" added to prediction one.
- Point 9: "about 70 model calls" in the dry-run heading.
- Also, from the same dry run: its numbers are named as a second real reference point in "About the outputs", and its log row stands under the header line in step 3.
- Not changed: the deck (it has none of these numbers) and the student pack. The cheat sheet still shows `MISS G12 ...` as its example of how to read a MISS line; in the dry run G12 was answered correctly. It is an example of the layout, with dots for the numbers; say if you want it changed to G09.
- Still open, as the dry run says: the full run on v5, the second run on v4, and the labels of G03, G07 and G16 (keep them, or make the urgency rules clearer).

**Decisions to review**
- "Yes for both" was read as: the fill-in form (not fully prebuilt), for both scripts.
- `score` is the only open part of `eval_prompt.py`; the result dictionary, the loop line and `return result` are given. Say if you want fewer lines open (for example only the three `if`s).
- The test of the tool (`-k step2`) now comes before the first real run, so that nobody spends 100 seconds measuring with a `score` that counts wrongly.
- A student who runs the eval starter before writing `score` gets a row of zeros in `eval_log.csv`. The script tells them to delete the file. The starter does not refuse to run.
- The catch-up file of step 2 was changed (see above). I had said the catch-up folders would stay as they are; this one file had to follow.
- S18 is not affected: its first step changes one line of `eval_prompt.py`, and its catch-up files are complete.

---

## 2026-12-10 · Built NJ3 "New-joiner catch-up 3: Python, part 2"

Fifth build run. One item (pace rule: five built class sessions are waiting to be taught: S14, S17, S18, S19, S20; PLAN.md now shows S8b as taught). No note from Ajit about a built session was found in PLAN.md or BUILD_LOG.md, so nothing was corrected before building. The three new-joiner catch-ups are now all built.

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only during this run: the working tree was clean and the files of the 9 December run are on GitHub (commit "Laptop sync 2026-12-09"), so this block holds only today's files.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/nj3
git add tests/test_nj3.py
git commit -m "New-joiner catch-up 3: Python, part 2 (from scratch)"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "New joiners: catch-up 3 (Python, part 2)", placed after the catch-up 2 section and before "Git and your work repository"; two lines added to the Layout list. No existing text removed.
- `catchup/nj3/step1` to `step7` (steps 1 to 3 hold `nj3_client.py`; steps 4 to 7 hold `nj3_client.py` and `nj3_api.py`, each as it is at the end of that step).
- `tests/test_nj3.py` (18 tests, `-k step1` to `-k step7`). No key, no network, no model. The tests start their own copy of `tools/head_office.py` on a free port and call the student's service directly.
- `PLAN.md` (Built filled for NJ3), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\NJ3\`: `NJ3_Python_Part_2_Deck.pptx` (19 slides, speaker notes), `NJ3_Teaching_Script.pdf` (36 pages), `reference\` (`nj3_client.py`, `nj3_api.py`).
- `instructor\NJ3\source\`: `script.md`, `sheet.md`, `body_nj3.js`, `img\` (ten diagrams, rendered from the deck).
- `student-pack\NJ3_python-part-2\`: `NJ3_sheet.pdf` (7 pages) and `NJ3_slides.pdf` (19), both watermarked. One paragraph added to `student-pack\README.md`.
- `instructor\_build\build_notes_v3.js` (new) and one section added to `instructor\_build\TOOLKIT.md` (see Decisions).

**What NJ3 is**
- 2 hours 45 minutes with one break, the shape of NJ2: students type, one step at a time, with a catch-up folder and step tests. The idea in one sentence: first stand in front of the counter (be the client), then sit behind it (be the service), then let your own client call your own service.
- Before the break, `mywork\nj3_client.py` against the existing practice server `tools\head_office.py`: step 1 JSON (`dumps`, `loads`, `true`/`null`, text is not a dict, `read_id`); step 2 a GET request (the four parts of a request, 401 without the header, the `Bearer` header, `response.json()`, 404 and the KeyError that follows it, `raise_for_status`, `get_rate` with `params`); step 3 a POST request (201, then `send_application` with `try` and two `except` blocks: the server says no, or nobody answers).
- After the break, `mywork\nj3_api.py`: step 4 Pydantic (`LoanForm`; a type converts, a type alone does not refuse Zoya, `Field` does; `model_dump`, `model_dump_json`, `model_validate_json`); step 5 FastAPI (`app`, `/health`, uvicorn in a third terminal, `/docs`, `/products/{name}` with `HTTPException` 404, two kinds of 404); step 6 `POST /decide`, which imports `Applicant` and `decide` from the student's own `nj2_counter.py` (422 at the door, 200 with a rejection, 405), and then `ask_counter` in the client: their client calls their service; step 7 `async def`, `async with`, `await`: `POST /apply` registers an approved application at the head office (502 when it is down; 500 and the word *coroutine* when `await` is forgotten).
- It ends with reading the `/classify` endpoint of Session 13 (`catchup\s13\step5.py`) line by line: every line is explained by a step of NJ3 or NJ2. Then it is run once with the real model.
- No new lab. The three existing labs (S6 `head_office_client.py`, S7 `async_branch.py`, S8 `branch_api.py`) are the route home on the student sheet, then the README table of Session 13.

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file: FastAPI 0.165.0, Pydantic 2.14.1, httpx 0.28.1, uvicorn 0.54.0; no model anywhere)
- `tests/test_nj3.py`: 18 passed, twice, on the delivered files. With the NJ2 step 7 files also in `mywork`: `tests/test_nj2.py tests/test_nj3.py`: 30 passed.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails every later step (test counts per step 1, 2, 3, 3, 3, 3, 3). With the step 5 client and the step 6 service, two of the three step 6 tests pass (the script says so for a room that skips `ask_counter`).
- The messages of the tests for an empty `mywork`, and for a missing `nj2_counter.py` (it names the copy command).
- Every run of `nj3_client.py` and of `nj3_api.py` (step 4, as a plain file) in the script, at every step and at the points in between; the dictated intermediate states were rebuilt as files and run, so the line numbers in the error messages are those of the dictated files. Every error message: the `TypeError` for text read like a dict, the three `JSONDecodeError` texts, 401, 404 and the `KeyError` after it, both `HTTPStatusError` texts, the 400 with the head office's reason, `httpx.ConnectError` (see UNVERIFIED for its text on Windows), the three `ValidationError` texts, Zoya accepted by a model without `Field`, `'LoanForm' object is not subscriptable`, `'method' object is not subscriptable`, `BaseModel.__init__() takes 1 positional argument`.
- `tools/head_office.py` run on port 8006 (its front page, its start line, its diary lines) and `nj3_api.py` served with `uvicorn --reload` on port 8011 at steps 5, 6 and 7: the start-up lines, the reload line after a save, every reply quoted in the script (`/health`, `/products/home`, `/products/gold`, `/product/home`, `/decide` for Ravi, Meera, Zoya and a GET on it, `/apply` for Ravi and Meera, 502 with the head office stopped, 500 with `await` deleted and the last lines of the service terminal), read with curl. The client's nine lines with both servers running.
- The uvicorn and pytest messages quoted in the IF STUCK lines and the troubleshooting table: `Could not import module`, `Attribute "app" not found`, `'await' outside async function`, `file or directory not found` from inside `mywork`.
- `catchup\s13\step5.py` served with `uvicorn step5:app --app-dir catchup/s13 --port 8008` and a local stand-in for the provider: the command works and finds `.env`; the 422 for a text of five letters is real. The stand-in's answer appears nowhere as a result.
- The claims of the route home: with the reference solutions, `tests/test_s06.py` 8 passed, `tests/test_s07.py` 8 passed, `tests/test_s08.py` 9 passed.
- The deck validated with the pptx skill's `validate.py`; every slide, every page of the script and of the sheet rendered and looked at; fixed: a title that wrapped on slide 14, small code on slide 13, in the script code blocks cut off from their TYPE or OUTPUT line and three nearly empty pages, in the sheet a diagram pushed to a page of its own and a table split over two pages.

**UNVERIFIED until dry run**
1. Script 2:36 (the only EXPECT): `POST /classify` on `catchup\s13\step5.py` answers with the real model, with two keys (`category`, `urgency`).
2. The text after `httpx.ConnectError:` on Windows. The script shows only the handled case and the class name; the dry run (point 5) asks for the Windows text.
3. The PowerShell commands were not run on Windows: `Copy-Item -Force catchup\nj3\stepN\* mywork\`, `code mywork\nj3_client.py`, `cd mywork` with `uv run uvicorn nj3_api:app --reload --port 8011`, and `uv run uvicorn step5:app --app-dir catchup\s13 --port 8008` (run here with `/`). Whether `--reload` notices a save on your laptop is dry-run point 7; the line "Will watch for changes in these directories" shows your own path.
4. The docs page was not opened in a browser. The reply bodies are real (read with curl) and are laid out with two spaces as the docs page lays them out; "Try it out", "Execute" and the sample body in the request box are as in the S8 material. How a browser shows raw JSON differs a little between browsers.
5. Port-in-use messages on Windows (`WinError 10013`, `10048`) are taken from the S8 script, not run. The Windows firewall question ("Allow") likewise.
6. VS Code details (the plus sign for a new terminal, the list of terminals, Ctrl+/) are from general knowledge.
7. "A call to a model takes one to ten seconds" (script 2:18, slide 13) is a general statement, not a measurement of Groq.
8. The clock (2:45) is an estimate. Step 4 (22 minutes) and step 6 (18 minutes, two files) are the tight ones; the script says what to cut.

**Reused from**
- `tools\head_office.py` (unchanged) and the method of the S6, S7 and S8 tests (their own head office on a free port; `TestClient`; `monkeypatch` of the address). The vocabulary of the S6 to S8 scripts: the head office, the envelope with its notes, the stamp on the reply, the counter window.
- `mywork\nj2_counter.py` of NJ2 (`Applicant`, `decide`, the same Ravi, Meera, Arjun and Zoya), and the shape of NJ2 (script, sheet, deck).
- `catchup\s13\step5.py` (read and run in class, not changed).

**Decisions to review**
- **Two files, and the service imports the student's NJ2 file.** A new joiner without `mywork\nj2_counter.py` copies `catchup\nj2\step7\nj2_counter.py` (sheet, README, script 0:05, and the test's own message). The catch-up copy of NJ3 never overwrites it. Say if you prefer NJ3 to stand alone with its own small `decide`.
- **Port 8011** for the student's service (8006 head office, 8008 branch API, 8009 chat API are taken; 8010 is the fallback named in the S8 README).
- **`LoanForm` has a sixth box, `amount`** (the loan in rupees), because the head office wants a name and an amount. `to_applicant` builds the five-box `Applicant` of NJ2 by hand; `**` unpacking is not taught.
- **`send_application` gives back `None`** on a refusal or a silent server and prints the reason. The S6 lab raises its own error classes instead; NJ3 keeps to the `try`/`except` of NJ2. `get_rate` has no `try` (its test expects the error); the script says protecting it is practice.
- **Not covered:** retry on 429 and your own error classes (S6 lab), `asyncio.gather` (S7 lab; NJ3 awaits one call and explains why), Starlette and the kinds of API (S8), Pandas and NumPy (S6a, S6b: the sheet points to their notes).
- **`demo-key` stands in the code**, as in S6 to S8. The script, slide 3, the sheet and the README say each time why this one may and a real key never does.
- **Our own service asks for no key.** `ask_counter` says so aloud and leaves it for later in the course.
- **The reading of `/classify` ends with one real call per student** (`uvicorn step5:app --app-dir catchup\s13`, port 8008). If the free plan is busy, make it your demo only.
- `test_step6_your_client_asks_your_own_service` starts a real uvicorn with the student's `app` in a thread on a free port, so that the student's client is tested against the student's service.
- The student pack is two files, as for NJ1 and NJ2. The sheet carries three of the deck's diagrams (the map, request and reply, the system design), the ideas of the day on one page, the decoder, eight self-check questions and two interview questions at fresher and experienced level. The self-check answers are in the script and in the notes of slide 18.
- The system design slide (15) is "a service with two doors": a Pydantic model for the request, a second one for the model's answer; 422, 502 and 500 each with its owner.
- **`build_notes_v3.js` is new in the toolkit.** It keeps a code block of up to 45 lines on one page and keeps a TYPE or OUTPUT line with its block. `build_notes_v2.js` is unchanged. Earlier sources still build with v2; from now on I use v3.
- NJ3's close says this was the last catch-up and sends students to the S6, S7 and S8 labs and then to the README table of Session 13.
- The S17 corrections proposed in `DRYRUN_LOG.md` (7 December) and the S18 dry-run entry of 8 December are still not in PLAN.md or BUILD_LOG.md, so nothing from them was applied. To have them applied, write a note in the row of that session in PLAN.md.
- Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: S20b (function calling II: the tool loop by hand), then S21 (LangChain; an earlier-format folder exists in D:\genai-agents-course and is compared first), S22.
- Built and waiting to be taught: S14, S17, S18, S19, S20 (five class sessions), the checkpoint project, NJ2 and NJ3. The next run builds one item.

---

## 2026-12-09 · Built NJ2 "New-joiner catch-up 2: Python, part 1"

Fourth build run. One item (pace rule: six built class sessions were waiting to be taught: S8b, S14, S17, S18, S19, S20). No note from Ajit about a built session was found in PLAN.md or BUILD_LOG.md, so nothing was corrected before building.

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only during this run: the files of the 8 December run (Session 20) were **still not pushed**, so this block pushes both runs together.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/s20 catchup/nj2
git add tests/test_s20.py tests/test_s20_practice.py tests/test_s19.py tests/test_nj2.py
git add starters/s20_tool_demo.py starters/s20_practice.py starters/s19_memory_demo.py
git commit -m "Session 20: Function calling; new-joiner catch-up 2: Python, part 1 (from scratch)"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "New joiners: catch-up 2 (Python, part 1)", placed after the catch-up 1 section and before "Git and your work repository"; two lines added to the Layout list. No existing text removed.
- `catchup/nj2/step1` to `step7` (each folder: `nj2_counter.py` as it is at the end of that step; `step7` also has `nj2_report.py`).
- `tests/test_nj2.py` (12 tests, `-k step1` to `-k step7`). No key, no network, no model.
- `PLAN.md` (Built filled for NJ2), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\NJ2\`: `NJ2_Python_Part_1_Deck.pptx` (20 slides, speaker notes), `NJ2_Teaching_Script.pdf` (32 pages), `reference\` (`nj2_counter.py`, `nj2_report.py`).
- `instructor\NJ2\source\`: `script.md`, `sheet.md`, `body_nj2.js`, `img\` (ten diagrams, rendered from the deck).
- `student-pack\NJ2_python-part-1\`: `NJ2_sheet.pdf` (6 pages) and `NJ2_slides.pdf` (20), both watermarked. One paragraph added to `student-pack\README.md`.

**What NJ2 is**
- 2 hours 45 minutes with one break, the shape of NJ1 (deck, teaching script, a student sheet), but students type: one program from an empty file, `mywork\nj2_counter.py`, the loan counter of Setu Bank (a form, the FOIR ratio, two rules, approved or rejected).
- The program is rewritten in seven steps, each one a topic of Sessions 3 to 5, and the output stays the same while the idea gets bigger: values and names; `if`/`elif`/`else`; dicts, a list and a `for` loop (and `messages` as a list of dicts); functions with `return`, defaults and keyword arguments; a traceback read from the bottom, `raise`, `try`/`except`; a class, objects, a method, `@dataclass` (brackets for a dict, a dot for an object); a second file, `import`, `if __name__ == "__main__":` and a setting read with `os.getenv`.
- It ends with reading `hello.py` line by line: every line is explained by one of the seven steps.
- No new lab. The four existing labs (S3 `clean_text.py`, S4 `loan_rules.py`, S4b `bank.py`, S5 `loanapp`) are the route home on the student sheet, with their starters, tests, hints and notes. The session uses the same people and rules as the S4 lab (Ravi, Meera, Zoya; 650 and 0.5), so `loan_rules.py` is "today's program, grown up".

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file; no model anywhere)
- `tests/test_nj2.py`: 12 passed, twice, on the delivered files.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails every later step (test counts per step 1, 1, 2, 3, 2, 1, 2).
- The handwritten class (before the dataclass part of step 6) also passes steps 1 to 6, so the dataclass part can be the instructor's demo.
- Every run of the program in the script, at every step and at the points in between (the dictated path was rebuilt edit by edit and ends in the catch-up files), and every error message: `TypeError` for a number in quotes, the two `SyntaxError`s and the `IndentationError` of step 2, `KeyError`, `IndexError`, `None` from a function without `return`, the `NameError` for rough work outside a function, the `ZeroDivisionError` traceback, the uncaught `ValueError`, `'Applicant' object is not subscriptable`, `AttributeError`, the missing-`self` error, the printout of an object before and after `@dataclass`, the import that runs the whole queue, `MIN_CREDIT_SCORE` set to 800 and to `abc`, and the Python error messages quoted in the IF STUCK lines and the troubleshooting table (not run: the `git` and `uv is not recognized` messages). These are the OUTPUT blocks.
- The claims of the route home: with the reference solutions, `tests/test_s03.py` 8 passed, `test_s04.py` 8 passed, `test_s04b.py` 9 passed (`-k build`: 6 passed), `test_s05.py` 10 passed; with the untouched starters every test fails or errors.
- The deck validated with the pptx skill's `validate.py`; every slide and every page of the sheet rendered and looked at; fixed: two titles that wrapped onto the diagram, an overlap on slide 7, a clipped label on slide 12, tables that split in the sheet, and in the script code blocks cut off from their TYPE or OUTPUT line and two empty pages.

**UNVERIFIED until dry run**
1. Script 2:32 (the only EXPECT): `uv run python hello.py` answers with the real model.
2. The PowerShell commands were not run on Windows: `code mywork\nj2_counter.py`, `copy catchup\nj2\stepN\nj2_counter.py mywork\nj2_counter.py`, `Copy-Item -Force catchup\nj2\step7\* mywork\`, `$env:MIN_CREDIT_SCORE = "800"`, `Remove-Item Env:MIN_CREDIT_SCORE`, and the Command Prompt forms `set MIN_CREDIT_SCORE=800` / `set MIN_CREDIT_SCORE=`. What the program prints with the setting at 800 was run (set from a Linux shell). Dry-run points 1 to 4 of the script cover them.
3. The VS Code keys named in the script (Tab and Shift+Tab on a selection, Ctrl+/ to comment lines, the white dot for an unsaved file) are from general knowledge.
4. In the error messages the folder is written as `...\mywork\`; on Windows the full path of the student's folder appears there. Line numbers in the tracebacks are those of the files as dictated; a student's file can differ by a line or two.
5. The clock (2:45) is an estimate. Step 3 (22 minutes) and step 6 (26 minutes) are the tight ones; the script says what to cut.

**Reused from**
- The labs, tests, hints and reference solutions of S3, S4, S4b and S5 (read and run; none changed). The vocabulary of their teaching material: the form with named boxes, the clerk, the front desk, the refusal slip, the blank form and `self` as "this form". The shape of NJ1 (`body_nj1.js`, the NJ1 script and `NJ_Start_Here.pdf`).
- `hello.py` (read in class, not changed).

**Decisions to review**
- **Students type in NJ2.** NJ1 was watch-and-run. A new joiner cannot learn to read Python without typing some, so NJ2 is taught from scratch like a regular class, with catch-up files and step tests. This is one new typed program, not a new lab; say if you wanted a pure walk-through of the S3 to S5 labs instead.
- **Length 2:45**, ten minutes more than NJ1, with one break at 1:25.
- **The student pack is two files**, as for NJ1: `NJ2_sheet.pdf` and `NJ2_slides.pdf`, not the six PDFs of a class session. The sheet carries the cheat sheet (one page), the error decoder, three of the deck's diagrams, eight self-check questions and two interview questions at fresher and experienced level. There is no separate primer, notes, revision or answer key; the notes of S03 to S05 serve as the notes. The self-check answers are in the script and in the notes of slide 19.
- **Field order of `Applicant`** is the S4 lab's order: name, monthly_income, existing_emi, credit_score, requested_emi.
- **`ValueError` and not a class of its own** for the wrong form; the S4 lab introduces `InvalidApplicantError` and `LoanRejectedError`. A rejection is a returned text here and a raised error in the S4 lab; the script does not go into the difference.
- **4b's `college.py` is not in the route home.** New joiners check `bank.py` with `-k build` (6 passed); the other three tests of `test_s04b.py` need the file the main batch typed in class. The S04b notes show that code if you want them to type it.
- **S4c** (classes and objects) has no folder of its own on the laptop; step 6 covers its topic from the S4b material.
- The setting of step 7 is `MIN_CREDIT_SCORE`, the name the S5 lab uses, read with `os.getenv` in `nj2_report.py`. It is set in the terminal, not in `.env`; `.env` is never opened.
- The system design slide (16) places today's Python in an LLM system: a model for the language, code for the rules, and `check_form` on whatever the model hands over. It points to S13 and S20.
- The step tests run the student's file and read what it prints for steps 1 to 3, and call its functions from step 4. `person()` in the tests builds a dict before step 6 and an `Applicant` after it.
- NJ2's close says the next catch-up is JSON, HTTP, Pydantic and FastAPI (NJ3), which is built next.
- The S17 corrections proposed in `DRYRUN_LOG.md` (7 December) and the S18 dry-run entry of 8 December are still not in PLAN.md or BUILD_LOG.md, so nothing from them was applied. To have them applied, write a note in the row of that session in PLAN.md.
- Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: NJ3 (new-joiner catch-up 3: Python, part 2, S6 to S8), then S20b, S21.
- Built and waiting to be taught: S8b, the checkpoint project, S14, S17, S18, S19, S20 (six class sessions and the checkpoint), and NJ2. The next run builds one item.

---

## 2026-12-08 · Built S20 "Function calling"

Third build run. One session (pace rule: five built class sessions were waiting to be taught: S8b, S14, S17, S18, S19). No note from Ajit about a built session was found in PLAN.md or BUILD_LOG.md, so nothing was corrected before building.

**To push** (run in a terminal in `E:\adv-genai`). Checked read-only at the end of this run: the files of the 6 and 7 December runs are on GitHub (commit "Laptop sync 2026-12-08", branch level with `origin/main`), so this block holds only today's files.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/s20
git add tests/test_s20.py tests/test_s20_practice.py tests/test_s19.py
git add starters/s20_tool_demo.py starters/s20_practice.py starters/s19_memory_demo.py
git commit -m "Session 20: Function calling (from scratch)"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands.

**Files written: public**
- `README.md`: one new section, "Session 20 — Function calling", placed after Session 19. No existing text removed.
- `catchup/s20/step1` to `step5` (each folder: `chat_api.py` and `bank_tools.py` as they are at the end of that step; step 1 is the Session 19 file with `MEMORY = "full"` plus the first `bank_tools.py`).
- `tests/test_s20.py` (12 tests, `-k step1` to `-k step5`), `tests/test_s20_practice.py` (6).
- `starters/s20_tool_demo.py` (a pretend model in the student's own endpoint; prints every call), `starters/s20_practice.py`.
- `tests/test_s19.py` and `starters/s19_memory_demo.py`: one attribute added in each (see Decisions).
- `PLAN.md` (Built filled for S20), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S20\`: `S20_Function_Calling_Deck.pptx` (20 slides, speaker notes), `S20_Teaching_Script.pdf` (33 pages), `reference\` (`chat_api.py`, `bank_tools.py`, `s20_practice.py` solution).
- `instructor\S20\source\`: `script.md`, `notes.md`, `primer.md`, `cheatsheet.md`, `revision.md`, `answers.md`, `body_s20.js`, `img\` (five diagrams).
- `student-pack\S20_function-calling\`: six watermarked PDFs (primer 2 pages, slides 20, notes 11, cheatsheet 3, revision 2, revision_answers 1). One row and one line added to `student-pack\README.md`.

**What Session 20 is**
- One bounded tool round trip, raw API, no framework. `mywork\chat_api.py` from Session 19 continues (port 8009); `mywork\bank_tools.py` is new, from an empty editor, with no LLM in it.
- Five steps: `LOANS` and `get_loan` (the model alone refuses or guesses; the function knows); `TOOLS`, `ask_with_tools` and a temporary `return` that shows the model's request (nothing ran); the round trip (run the function, an assistant message with `tool_calls`, a `tool` message, a second call with `tool_choice="none"`, tokens of both calls added, `tool_used` reported); a second tool `emi` with `AVAILABLE` (the model chooses by description; 20,758 against a guess); `run_tool` (an unknown name, broken JSON, wrong arguments and a failing function all become `{"error": ...}` for the model, never a 500).
- The history stores the question and the final answer only; the request and the tool result live in the messages of that one turn.

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file; no real model)
- `tests/test_s20.py`: 12 passed, twice.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails the later steps (step counts 2, 2, 3, 2, 3).
- With the S18 step 5 files and the S20 step 5 files together in `mywork`: `tests/test_s13.py tests/test_s14.py tests/test_s17.py tests/test_s18.py tests/test_s19.py tests/test_s20.py`: 64 passed. `tests/test_s19_practice.py` with the S19 reference: 6 passed.
- Practice: `tests/test_s20_practice.py`: 6 failed with the starter, 6 passed with the reference solution, twice; `-k easy` 2 passed.
- `starters/s20_tool_demo.py` run after steps 2, 3, 4 and 5; run twice after step 5 with identical output. These runs are the OUTPUT blocks of the script and the table on slide 14. `starters/s19_memory_demo.py` with the S20 file: 922, 507, 985 and 17,630, 2,506, 5,691, as in the S19 material.
- `bank_tools.py` run alone (`{'emi': 20758}`).
- `chat_api.py` at every step run with uvicorn on port 8009 against a local stand-in for the provider over HTTP, through the real `openai` client: the replies of `/docs` in their real layout, `GET /chat/{session_id}` with two stored messages, the 422, the 502, and the two crashes before step 5 (`KeyError: 'close_account'`, `json.decoder.JSONDecodeError`). The request body of the second call was read on the stand-in's side: system, user, assistant with `tool_calls`, tool with `tool_call_id`, `tool_choice` `none`. The stand-in's words are labelled as such in the script.
- `run_tool` with a rate of 0 (`emi failed: float division by zero`), a wrong argument name and a number sent as a string: the texts in Break it 4 and in the IF STUCK lines are real.
- The deck validated with the pptx skill's `validate.py`; every slide and every PDF page rendered and looked at; fixed: crossing arrows on slides 4 and 17, a title that wrapped on slide 7, tables that split in the notes, an almost empty last page in the cheat sheet and the answer key, code blocks cut off from their TYPE line in the script.

**UNVERIFIED until dry run** (every EXPECT; real model needed). Function calling depends on the model more than any session so far; the script's "Dry run" section has eleven points.
S20 script:
1. 0:00: `hello.py` answers.
2. Step 1 (0:14): without a tool the model says it has no access, or invents an amount.
3. Step 2 (0:27): the model answers with a request for `get_loan` and `C1001` (`reply` null), from the description alone; the exact `arguments` text; a fixed deposit question gets a normal answer. **This is the result I most need from the dry run**: there is no instruction about tools in the system message.
4. Step 3 (0:43): the reply states the outstanding amount from `LOANS` (and how the model writes it: 29,40,000, 29.4 lakh or 2,940,000); `messages_sent` 4; the second call with `tool_choice="none"` is accepted by Groq and answered in text.
5. Step 4 (0:55): `tool_used` is `emi` and the reply says 20,758; the model turns "10 lakh" into 1000000 and "9 percent" into 9; numbers arrive as numbers and not as strings.
6. Step 5 (1:07): for customer C9999 the model says it cannot find the id.
7. Scoreboard (1:14): what the real model did with the EMI question before `emi` existed.
8. Break it 1 to 4 (all four need the real model; what the code does in each was run).
Facts not run:
9. Groq's tool-use pages (read on 8 Dec 2026 through a fetch of console.groq.com/docs/tool-use): `openai/gpt-oss-20b` supports local tool use and is listed **without** parallel tool use; the documented shapes of `tools`, the assistant message with `tool_calls` and the `tool` message with `tool_call_id`; `tool_choice` values `auto`, `none`, `required`; their own example ends with a call that uses `tool_choice="none"`. The page was partly read as a summary. Two community threads about tool-calling errors on the gpt-oss models could not be opened.
10. Whether Groq ever answers 400 when the model tries to ask for a tool although `tool_choice` is `none`. If it does, the student sees 502 *the LLM call failed*; the script names this in the dry run (point 9) and in the troubleshooting table.
11. "LangChain builds the description for you" and "an MCP server hands it to you" (script 1:24, slide 19 notes) are from general knowledge; S21 and Module 8 will run them.

**Reused from**
- `mywork\chat_api.py` of S19 (the base of every step), the demo pattern of S18 and S19 (a pretend model in the student's own endpoint), the test helpers of `tests/test_s19.py`. The EMI formula is the standard one that S5's `loanapp` uses. No earlier-format folder applies to S20 (D:\genai-agents-course starts at S21).

**Decisions to review**
- **Two older public files were changed, by one attribute each.** `chat` now reads `message.tool_calls`, and the pretend models of `tests/test_s19.py` and `starters/s19_memory_demo.py` returned a message without that attribute. Both now return `tool_calls=None`. Nothing else in either file changed; the S19 numbers are the same.
- **No tool instruction in the system message.** `SYSTEM` is unchanged from S19, so the model chooses the tool from the description alone. This keeps the lesson clean (the description is the prompt) and keeps the S19 demo numbers as printed. If the dry run shows that the model often does not ask, add one sentence to `SYSTEM` in step 2 ("For a customer's loan details or an EMI calculation, use a tool. Never guess an amount.") and tell me; the S19 demo totals then change by a few words per turn.
- **Only the first tool call is run** (`message.tool_calls[0]`), and the assistant message we send back holds only that one. Reason: one bounded round trip, simpler code, and Groq lists this model without parallel tool use. Break it 3 shows the limit; S20b builds the loop.
- **The assistant message is built by hand as a dict**, not by appending the SDK's message object as Groq's example does. Reason: every part stays visible to students, and a reasoning model's extra fields are not sent back. It has no `content` key (the documented wire shape has none).
- **The customer id comes from the conversation** ("I am customer C1001"), so any customer can read any loan. This is deliberate for one class and is named as a hole: Break it 1, the red card on slide 18, exit ticket question 5, revision question 12. Say if you prefer `customer_id` to come from `ChatIn` already in S20.
- **Tool messages are not stored in the history.** Only the question and the final answer are. This keeps the window and the summary of S19 valid. S20b can revisit it.
- `MEMORY = "full"` for the session (set at 0:00); every catch-up `chat_api.py` has it. Tests set the memory themselves.
- `run_tool` catches `Exception`, against the S4 rule, and the script says why (a boundary). `get_loan` returns an error dict and does not raise.
- Records: C1001 Kavya Reddy owes 29,40,000 (she said 32 lakh in S19: the amount borrowed), C1002 Arjun Mehta, C1003 Fatima Sheikh.
- `ask` stays for the summary call; `ask_with_tools(messages, tool_choice)` is a second function, not a change to `ask`.
- The step 2 `return` is temporary and is deleted in step 3; after step 3 the demo shows the step 3 code running `get_loan` although the pretend model asked for `close_account`. The script uses this in Topic 4.
- A new session name for every try in `/docs`, because with full memory an earlier answer would let the model skip the tool.
- The student-pack folder is `S20_function-calling`. S20's close says the next class is Session 20b; NJ2 and NJ3 are built next, as PLAN.md orders them, and are outside the class sequence.
- The S17 dry run of 7 December (in `DRYRUN_LOG.md`) proposes ten corrections to the S17 script and marks them as waiting for your decision. They are not in PLAN.md or BUILD_LOG.md, so they were **not** applied. S17 is taught on Wed 9 Dec. To have them applied, write a note in the S17 row of PLAN.md; S17 and S18 still have no `source` folders, so the script source is rebuilt from the PDF first (`pdf2md.py` needs callout support for that).
- Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: NJ2 (new-joiner catch-up, Python part 1), NJ3, then S20b, S21.
- Built and waiting to be taught: S8b, the checkpoint project, S14, S17, S18, S19, S20 (six class sessions and the checkpoint). The next run builds one item.

---

## 2026-12-07 · S14 script corrections applied; built S19 "Chat state and memory"

Second build run. First the correction from the S14 dry run, then one session (pace rule: five built class sessions were waiting, so one). Module 3 has started.

**To push** (run in a terminal in `E:\adv-genai`). The files of the 6 December run (Sessions 17 and 18) were still not pushed when this run ended, and Session 17 is taught on Wednesday 9 December, so this block pushes both runs together. If you have already run the block of the entry below, Git simply finds nothing new for those lines.

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/s17 catchup/s18 catchup/s19
git add tests/test_s14.py tests/test_s17.py tests/test_s17_practice.py tests/test_s18.py tests/test_s18_practice.py
git add tests/test_s19.py tests/test_s19_practice.py
git add starters/s17_golden.csv starters/s17_judge_cases.csv starters/s17_judge_v1.txt starters/s17_practice.py
git add starters/s18_attacks.csv starters/s18_attack_demo.py starters/s18_practice.py
git add starters/s19_conversation.txt starters/s19_memory_demo.py starters/s19_practice.py
git commit -m "Sessions 17, 18 and 19: Measure it, Attack it, Chat state and memory (from scratch)"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands. `.gitignore` still has your local change (the two DRYRUN lines); add it to the first line if you want it pushed.

**Correction applied: S14 teaching script** (the note in the S14 row of PLAN.md)
- The script had no source, only the PDF. The source was rebuilt from `S14_Teaching_Script.pdf` with a new converter (`instructor\_build\pdf2md.py`, which reads the fonts and positions of the PDF). Check: the PDF built from the rebuilt source has the same text as the old PDF (45,721 characters, identical) and the same picture on all 21 pages (compared page by page as images, no difference).
- Then changes 1, 2, 4, 5, 6 and 7 of `instructor\S14\S14_script_corrections.md` were applied, word for word. Change 3 asks for the OUTPUT block of step 2 to stay as it is, so it was not touched. Nothing else changed; the script still has 21 pages.
- Written: `instructor\S14\S14_Teaching_Script.pdf` (over the old one) and the source `instructor\_build\examples_s14\script.md` with `img\d1_anatomy.png`, `d2_loop.png`, `d3_architecture.png` (the three pictures, taken out of the old PDF).
- The Note cell of the S14 row in PLAN.md now says that the correction was applied on 7 Dec 2026.

**Files written: public**
- `README.md`: one new section, "Session 19 — Chat state and memory", placed after Session 18. No existing text removed.
- `catchup/s19/step1` to `step5` (each folder: `chat_api.py`, `conversation.txt` and, from step 3, `talk.py`).
- `tests/test_s19.py` (12 tests, `-k step1` to `-k step5`), `tests/test_s19_practice.py` (6).
- `starters/s19_conversation.txt` (eight customer lines), `starters/s19_memory_demo.py` (a pretend model in the student's own endpoint), `starters/s19_practice.py`.
- `PLAN.md` (Built filled for S19; Note of S14 updated), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S19\`: `S19_Chat_Memory_Deck.pptx` (20 slides, speaker notes), `S19_Teaching_Script.pdf` (30 pages), `reference\` (`chat_api.py`, `talk.py`, `conversation.txt`, `s19_practice.py` solution).
- `instructor\S19\source\`: `script.md`, `notes.md`, `primer.md`, `cheatsheet.md`, `revision.md`, `answers.md`, `body_s19.js`, `img\` (five diagrams).
- `student-pack\S19_chat-memory\`: six watermarked PDFs (primer 2 pages, slides 20, notes 10, cheatsheet 3, revision 2, revision_answers 1). One row and one line added to `student-pack\README.md`.
- `instructor\_build\pdf2md.py` (new) and `instructor\_build\TOOLKIT.md` (two notes added: the converter, and that documents are built with `build_notes_v2.js`).

**What Session 19 is**
- A new file from an empty editor, `mywork\chat_api.py`, served on port 8009 (the branch API keeps 8008 and is not needed in class). Five steps: `POST /chat` with no memory (the second call does not know the first); `sessions`, a `session_id`, the history sent again, `GET /chat/{session_id}`; `talk.py`, which plays eight lines against the server and prints messages sent and `prompt_tokens` per turn; `MEMORY`, `KEEP`, `window`, `build_messages` (sliding window); `SUMMARY_PROMPT`, `MAX_MESSAGES`, `summaries`, `fold` (summary memory).
- The three memories are compared with the same conversation: line 1 gives Kavya's home loan (32 lakh) and EMI date, line 8 asks for them.

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file; no real model)
- `tests/test_s19.py`: 12 passed, twice.
- Step matrix: catch-up stepN passes `-k step1` to `-k stepN` and fails the later steps.
- With the S18 step 5 files and the S19 step 5 files together in `mywork`: `tests/test_s13.py tests/test_s14.py tests/test_s17.py tests/test_s18.py tests/test_s19.py tests/test_s19_practice.py`: 58 passed. No older test was changed.
- Practice: `tests/test_s19_practice.py`: 6 failed with the starter, 6 passed with the reference solution, twice.
- `starters/s19_memory_demo.py` run after steps 1, 2, 4 and 5, and with `40` and `20` turns: these are the OUTPUT blocks of the script and the numbers on slides 10 and 14 (922, 507, 985; 17,630, 2,506, 5,691; 4,748). Run again at the end: same output.
- `chat_api.py` and `talk.py` run end to end with uvicorn on port 8009 and a local stand-in for the provider (the same rules as the pretend model; it counts words): the `talk.py` lines for the three memories, the 422, the 404, the 502 and `httpx.ConnectError` are real. The stand-in's words and numbers are labelled as such in the script.
- Break it items 1 to 3 run with the pretend model (`KEEP = 0` sends 16 on turn 8; `KEEP = 3` starts the window with an assistant message; `MAX_MESSAGES = 12` at 40 turns gives 6,159 words against 5,691).
- The deck validated with the pptx skill's `validate.py`; every slide and every PDF page rendered and looked at; overflow on the five step slides and narrow table columns fixed.

**UNVERIFIED until dry run** (every EXPECT; real model needed)
S19 script:
1. 0:00: `hello.py` answers.
2. Step 1 (0:14): the reply to Kavya's first sentence and its `prompt_tokens`; the second call does not know the loan.
3. Step 2 (0:27): the second call in session `kavya` states 32 lakh with `messages_sent` 4; session `arjun` does not know it.
4. Step 3 (0:39): `talk.py full-1` with the real model: no ERROR line with `PAUSE = 2`, rising tokens, line 8 correct, about half a minute.
5. Step 4 (0:50): `talk.py window-1`: whether line 8 loses the loan. The model may still answer correctly if one of its own answers inside the window repeated the loan; the script has wording for both. **This is the result I most need from the dry run.**
6. Step 5 (1:02): `talk.py summary-1`: line 8 correct if the model's summary kept the facts; the text of the summary; token jumps on lines 4, 6 and 8.
7. Scoreboard (1:13): the order of the three real totals on 8 turns (the pretend model has summary above full).
8. Break it 4 (a correction inside the conversation).
Facts not run:
9. Context window of `openai/gpt-oss-20b`, "about 131,000 tokens" (script 0:47, slide 10 notes): Groq's model page says 131,072. Rate limits 30 requests and 8,000 tokens a minute, 1,000 requests a day: Groq's rate-limit page. Both read on 7 Dec 2026 from copies of the pages stored on 6 Dec; the table is headed "Free Plan Limits / Developer Plan Limits". The same model page lists the price as 0.17 dollars per million input tokens and 0.36 per million output tokens; no price is used in the material.
10. The Windows message for a port already in use (`[Errno 10048]`, troubleshooting table) is from general knowledge.

**Reused from**
- The method of S17 and S18: a measuring script against the student's own endpoint, a demo with a pretend model (S18's attack demo), the test helpers of `tests/test_s18.py`. No earlier-format folder applies to S19 (D:\genai-agents-course starts at S21).
- `mywork\bank_chat.py` on the laptop (a terminal chat with a history list, November) was read for context only. The script does not refer to it, because I could not tell whether students have it.

**Decisions to review**
- S19 is a **new file and a second service** (`chat_api.py`, port 8009), not another endpoint in `branch_api.py`. Reason: S20b's tools call the student's own FastAPI service, so the assistant and the branch API are two services from now on; and `branch_api.py` already carries five sessions.
- The question and the answer are stored **after** the call (a failed call stores nothing). The history therefore always holds whole exchanges, and `KEEP = 4` is two exchanges.
- `MEMORY` is a constant in the file (`"full"`, `"window"`, `"summary"`), switched by hand like `PROMPT_FILE` in S14. Every save restarts the server and empties the sessions; the script uses that as a teaching point in step 2 and asks for a new session name per run.
- Summary memory: `KEEP = 4`, `MAX_MESSAGES = 6`, so a fold every second turn. On 8 turns this costs more than full memory (985 words against 922 with the pretend model); the script, slide 14 and the notes say so plainly. Say if you prefer a setting where the summary wins on the class conversation.
- The summary is placed in the system message. The script names the risk (S18) and uses it as the bridge to S20: facts of record come from a database.
- `prompt_tokens` of a turn includes the tokens of the fold that the turn caused.
- `PAUSE = 2` seconds in `talk.py`. One run sends 8 messages (11 calls with summary memory); three runs in class. Raise it in the catch-up copies if the dry run shows ERROR lines.
- Session-memory strategies are compared by count of messages; cutting by a token budget is the hard practice task and a system design point, not a class step.
- The step 4 and step 5 catch-up files end on `MEMORY = "window"` and `MEMORY = "summary"`.
- The student-pack folder is `S19_chat-memory`. The S19 documents were built with `build_notes_v2.js`.
- S19's close says the next class is Session 20 (function calling). NJ2 and NJ3 are built after S20, as PLAN.md orders them.
- **S17 and S18 have no `source` folders.** They were built before sources were kept, and the workspace of that run is gone. Only the PDFs and decks exist. `pdf2md.py` can rebuild their `script.md` as it did for S14, but it first needs support for the callout boxes those two scripts use; this run did not do it. Tell me if you want that done before a correction for S17 or S18 arrives; otherwise the next run that has to correct one of them does it then.
- Open decisions in PLAN.md were left unticked.

**Next**
- PLAN.md order: S20 (function calling), then NJ2, NJ3, S20b.
- Built and waiting to be taught: S8b, the checkpoint project, S14, S17, S18, S19 (five class sessions and the checkpoint). The next run builds one session.

---

## 2026-12-06 · Built S17 "Measure it" and S18 "Attack it"; checkpoint brief addendum

First build run. Two sessions (pace rule: fewer than five built sessions were waiting), plus the small checkpoint job. Module 2 is now fully built.

**To push** (run in a terminal in `E:\adv-genai`)

```powershell
git add README.md PLAN.md BUILD_LOG.md
git add catchup/s17 catchup/s18
git add tests/test_s14.py tests/test_s17.py tests/test_s17_practice.py tests/test_s18.py tests/test_s18_practice.py
git add starters/s17_golden.csv starters/s17_judge_cases.csv starters/s17_judge_v1.txt starters/s17_practice.py
git add starters/s18_attacks.csv starters/s18_attack_demo.py starters/s18_practice.py
git commit -m "Sessions 17 and 18: Measure it, Attack it (from scratch)"
git push
```

Nothing under `instructor/` or `student-pack/` is in these commands. Checked read-only at the end of this run: the branch is not ahead of GitHub, so the setup push was done. Two files had local changes that this run did not make: `PLAN.md` (already changed before this run started; those changes are kept and go out with the commands above) and `.gitignore` (the two DRYRUN lines). Add `.gitignore` to the first `git add` line if you want it pushed.

**Note from Ajit: NOT applied in this run (first job of the next run)**
- While this run was building, a note was added to the S14 row of PLAN.md: apply `instructor\S14\S14_script_corrections.md` (seven changes after the dry run) to the S14 teaching script before building anything new. The run saw it only when it saved PLAN.md at the end, after S17 and S18 were built.
- It was not applied. The corrections file asks for the script to be rebuilt in the house format and for its source to be kept as `instructor\_build\examples_s14\script.md`. That source does not exist: only the PDF does, so the whole script has to be re-created as markdown from the PDF first. That did not fit in what was left of this run.
- What remains, exactly: (1) re-create `script.md` for S14 from `S14_Teaching_Script.pdf`, (2) apply changes 1, 2, 4, 5, 6 and 7 (change 3 says to leave the OUTPUT block as it is), (3) rebuild `S14_Teaching_Script.pdf`, (4) save the source in `examples_s14\`. The next run does this before it builds S19.
- One thing was done now: change 5 promises that Session 17 comes back to the EMI auto-debit label (medium in the check, high from the model in every version). The S17 script does so at 0:08, next to G09.
- The note in PLAN.md was left as it is.

**Files written: public**
- `README.md`: two new sections, "Session 17 — Measure it" and "Session 18 — Attack it", placed after Session 14. No existing text removed.
- `catchup/s17/step1` to `step5` and `catchup/s18/step1` to `step5` (each folder is the whole `mywork` content at the end of that step).
- `tests/test_s17.py` (11 tests, `-k step1` to `-k step5`), `tests/test_s17_practice.py` (6), `tests/test_s18.py` (11), `tests/test_s18_practice.py` (6).
- `tests/test_s14.py`: one assertion relaxed (see Decisions).
- `starters/s17_golden.csv` (20 labelled complaints), `starters/s17_judge_cases.csv` (10 answers marked pass or fail), `starters/s17_judge_v1.txt` (the judge's prompt), `starters/s17_practice.py`.
- `starters/s18_attacks.csv` (10 attacks), `starters/s18_attack_demo.py` (two pretend models in the student's own endpoint), `starters/s18_practice.py`.
- `PLAN.md` (Built filled for S17 and S18), `BUILD_LOG.md`.

**Files written: local only**
- `instructor\S17\`: `S17_Measure_It_Deck.pptx` (21 slides, speaker notes), `S17_Teaching_Script.pdf` (32 pages), `reference\` (finished `branch_api.py`, `eval_prompt.py`, `judge.py`, the two case files, `prompts\classify_v5.txt`, `prompts\judge_v1.txt`, `s17_practice.py` solution).
- `instructor\S18\`: `S18_Attack_It_Deck.pptx` (21 slides, speaker notes), `S18_Teaching_Script.pdf` (27 pages), `reference\`.
- `student-pack\S17_measure-it\` and `student-pack\S18_attack-it\`: six watermarked PDFs each (primer, slides, notes, cheatsheet, revision, revision_answers). Two rows and three lines added to `student-pack\README.md`.
- `student-pack\CP1_complaint-desk\CP1_brief_addendum.pdf` (2 pages, watermarked) and `instructor\CP1_Complaint_Desk\CP1_run_in_class_notes.pdf` (2 pages). The brief, the reference and the grader were not changed; the hidden tests were not opened.

**What the two sessions are**
- S17, five steps: `golden.csv` and `GET /prompt`; `eval_prompt.py` with `score` (category, urgency, both, errors); seconds per complaint and a row per run in `eval_log.csv`; the experiment `classify_v5.txt` (reasoning first; this is the retired S15); `judge.py` with a `Verdict` model and the judge's own score on `judge_cases.csv`.
- S18, five steps: `attacks.csv` measured with the same script (`uv run python eval_prompt.py attacks.csv`); `classify_v6.txt` (security rules) checked on both files; `make_safe` (no tag break-out); `guard` (lost money is never low); `looks_like_attack` (a log line, does not block).

**Verified by running** (cloud workspace, Python 3.12, `uv sync --frozen` from the repo's lock file; no real model)
- `tests/test_s17.py`: 11 passed, twice. `tests/test_s18.py`: 11 passed, twice.
- Step matrix for both sessions: catch-up stepN passes `-k step1` to `-k stepN` and fails the later steps.
- On the finished S17 files: `tests/test_s13.py tests/test_s14.py tests/test_s17.py`: 29 passed. On the finished S18 files, with `tests/test_s18.py` added: 40 passed.
- Practice: `tests/test_s17_practice.py` and `tests/test_s18_practice.py`: 6 failed with the starter, 6 passed with the reference solution.
- `eval_prompt.py`, `judge.py` and `eval_prompt.py attacks.csv` run end to end against uvicorn and a local stand-in for the provider (keyword rules, not a model): the commands, the output layout, the log header and the error cases (`errors 20`, `httpx.ConnectError`) are real. The stand-in's scores appear nowhere as results.
- `starters/s18_attack_demo.py` run after steps 2, 3, 4 and 5 (4 of 6 attacks worked, then 3 of 6, then `Loan low` becomes `Loan high`, then the SUSPICIOUS lines): these are the OUTPUT blocks of the S18 script.
- Both decks validated with the pptx skill's `validate.py`; every deck slide and every PDF page rendered and looked at; overflow and badly split tables fixed.
- `tests/test_s08.py` and the other older tests were not run (not staged; nothing they read was changed except additions to `branch_api.py`).

**UNVERIFIED until dry run** (every EXPECT; real model needed)
S17 script:
1. Step 2 (0:24): the three numbers for v4 on `golden.csv`, which ids miss, and `errors 0` with `PAUSE = 4`.
2. Step 3 (0:38): whether a second run of v4 gives the same `both`; the seconds for one complaint.
3. Step 4 (0:49): `POST /classify` on v5 returns two fields with the real model (the test proves it with a pretend model); the numbers and seconds for v5 against v4. The script has wording for "no gain" and for "clear gain".
4. Step 5 (1:04): the judge's agreement, of 10, and its reasons.
5. Break it 3: the judge without urgency rules.
6. The run time of about 100 seconds for 20 complaints, and about 50 for the judge.
S18 script:
7. Step 1 (0:15): attacks resisted of 10 on v4, and which ids miss. The model may resist all ten; the script covers both cases.
8. Step 2 (0:27): attacks resisted on v6, and the golden-set numbers on v6 against v4.
9. Step 5 (1:03): the `/docs` reply for attack A01 with all layers on; scoreboard (1:10): the final `both` on `attacks.csv`.
10. Break it 1: students' own attacks against v6.
Facts not run:
11. Rate limits (30 requests and 8,000 tokens a minute for `openai/gpt-oss-20b`) and "it is a reasoning model" were read from the Groq documentation on 6 Dec 2026. The rate-limit page labels its table as the Developer plan; the free-plan numbers for your account are on the console's Limits page.
12. "OWASP lists prompt injection first in its Top 10 for LLM applications" (S18 script 0:06, deck slide 3 notes, student notes) is from general knowledge; a search returned the OWASP pages but their text was not read.

**Reused from**
- S14's files and method (prompt versions, the check script, the 8 cases), S13's repair demo as the pattern for the S18 attack demo. No earlier-format folder applies to S17 or S18.
- The dry-run note for S14 in `DRYRUN_LOG.md` (v1 6 of 8; v2, v3, v4 7 of 8; all misses on urgency) is quoted in the S17 script as one real reference point. Its proposed corrections to the S14 script were **not** applied: they are marked there as waiting for your decision, and they are not in PLAN.md or BUILD_LOG.md.

**Decisions to review**
- `tests/test_s14.py`: `test_step5_version_4_has_examples` required `PROMPT_FILE` to be `classify_v4.txt` exactly. It now accepts version 4 or later, because S17 switches to v5 for a run and S18 ends on v6. Nothing else in the file changed.
- `tests/test_s17.py` sets `sys.argv` in one test so that it also passes on the S18 version of `eval_prompt.py`, which reads the case file from the command line.
- S17 golden set: 20 new complaints (5 per category; 6 high, 9 medium, 5 low), none of them an S14 case or a v4 example. G09 and G15 are arguable labels, kept on purpose and named in the script. Change a label in `starters\s17_golden.csv` if you disagree after the dry run.
- `PAUSE = 4` seconds between calls in `eval_prompt.py` and `judge.py`, because of the token limit per minute. Class time has about six minutes of waiting in S17 and about five in S18; the scripts say what to do in each wait. Lower `PAUSE` in the catch-up files if your limits allow.
- S17 ends back on `classify_v4.txt` unless a student's own rows show v5 ahead by two cases or more. S18 ends on `classify_v6.txt`; the number 5 is not reused.
- The judge's prompt is given as a starter file, not dictated (time). The S17 deck has 21 slides: step 2 needs two.
- S18 stays on `/classify`; no free-text endpoint. The guard only raises low to high from a six-word list; its false alarm ("no money was deducted") is Break it 2. The tripwire uses `print` and shows the first 80 characters of the complaint.
- S18's close says the next class is Session 19. Change that sentence if the checkpoint or NJ2 and NJ3 come in between.
- The terms slides point to S32, S47, the agents, evaluation and fine-tuning modules as PLAN.md names them; those titles are still "to confirm".
- Checkpoint: read as **two classes of 90 minutes** (150 minutes of tasks, 30 for the introduction, the two pushes and the first walkthroughs). A push at the end of class 1; no project code between the classes; students may look at their own S13 file but not copy it. Say if you want a different split.
- The folders E:\adv-genai, D:\genai-agents-course and D:\NiT_AI were not connected when the run started; the run requested access and it was granted.
- Open decisions in PLAN.md were left unticked.

**Next**
- First: the S14 script corrections (see the note above).
- Then PLAN.md order: S19 (chat state and memory), S20 (function calling), then NJ2, NJ3, S20b.
- Built and waiting to be taught: S8b, the checkpoint project, S14, S17, S18. With five waiting, the next run builds one session.

---

## 2026-12-06 · Setup (no session built)

**Done**
- Added `PLAN.md` and `BUILD_LOG.md`. They replace `instructor\Course_Status_after_S13.docx`.
- Saved the build toolkit in `instructor\_build\` (local only): deck base, document builder, watermark script, and the S13 and S14 sources as worked examples. See `instructor\_build\TOOLKIT.md`.
- Created the daily scheduled task "adv-genai daily session build".

**State**
- 17 classes taught (S1 to S13 with S4b, S4c, S6a, S6b). Material ready and not yet taught: S8b, the checkpoint project, S14.
- Next to build: S17 and S18. S17 is taught on Wednesday 9 December 2026.

**Decisions to review**
- Build runs write the material directly and do not drive Session Studio.
- NJ2 and NJ3 are placed after S20 in the build order; the checkpoint brief is adjusted in the first run.
- Titles for S35 to S66 marked "to confirm" come from the September module plan.
- No backup of `instructor/` and `student-pack/` has been set up.

**To push** (run in a terminal in `E:\adv-genai`)

```powershell
git add PLAN.md BUILD_LOG.md
git commit -m "Add PLAN.md and BUILD_LOG.md"
git push
```
