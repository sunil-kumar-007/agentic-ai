# PLAN: Advanced Agentic AI and AI Agents with Generative AI (adv-genai)

This file says what is planned and what is built. `BUILD_LOG.md` says what each build run did. A new chat or build run starts by reading both.

## Rules

- The rows are in build order. A build run takes the first row whose **Built** cell is empty.
- **Built** is filled by the build run, with the date. **Dry run** and **Taught** are filled by Ajit only. No agent marks a session as dry-run or taught.
- A session number never changes. Extra classes carry a letter (S20b follows S20). S15 and S16 are retired: their content is inside S14 and S17.
- Pace: two sessions per run until five built sessions are waiting to be taught, then one per run.
- Public repo: README section, `labs/`, `starters/`, `catchup/sNN/`, `tests/`. Local only, never pushed: `instructor/SNN/` and `student-pack/SNN_topic/`.

## Count

75 classes of 90 minutes: 64 numbered sessions and 11 lettered sessions. On 6 December 2026, 17 were taught and 56 were unbuilt. Rows marked CP, MP and NJ are the checkpoint project, the mini-projects and the new-joiner catch-ups; they are built in sequence with the sessions around them.

## Sessions

| # | Session | Module | Topic | Built | Dry run | Taught | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | S1 | 0 | Kickoff, Git and GitHub | yes |  | yes |  |
| 2 | S2 | 0 | Environment and first LLM call | yes |  | yes |  |
| 3 | S3 | 0 | Python essentials 1 | yes |  | yes |  |
| 4 | S4 | 0 | Python essentials 2 | yes |  | yes |  |
| 5 | S4b | 0 | Bridge: from functions to objects | yes |  | yes |  |
| 6 | S4c | 0 | Bridge: classes and objects | yes |  | yes |  |
| 7 | S5 | 0 | Classes and project structure | yes |  | yes |  |
| 8 | S6 | 0 | JSON, HTTP and REST | yes |  | yes |  |
| 9 | S6a | 0 | Pandas for AI | yes |  | yes |  |
| 10 | S6b | 0 | NumPy for AI | yes |  | yes |  |
| 11 | S7 | 0 | Async and Pydantic | yes |  | yes |  |
| 12 | S8 | 0 | APIs, Starlette and FastAPI | yes |  | yes |  |
| 13 | S9 | 1 | How LLMs work (9a first call, 9b tokens, attention, training) | yes |  | yes |  |
| 14 | S10 | 1 | Model landscape | yes |  | yes |  |
| 15 | S11 | 1 | Multi-provider calls | yes |  | yes |  |
| 16 | S12 | 1 | Local and open-weight models | yes |  | yes |  |
| 17 | S13 | 1 | Structured output: the /classify endpoint | yes |  | yes |  |
| 18 | S8b | 0 | An agent behind your API (CrewAI crew served by FastAPI) | yes | yes, 30 Nov | yes | Taught after S13 |
| 19 | CP1 | 0+1 | Checkpoint project: Complaint Desk | yes |  |  | Taught in class time. Brief to be adjusted for its position after S13 and S8b |
| 20 | S14 | 2 | Prompts that hold up | yes |  |  | Corrections of 6 Dec in `instructor\S14\S14_script_corrections.md` applied to the teaching script on 7 Dec 2026 (changes 1, 2, 4, 5, 6, 7; change 3 asks for no change). Source: `instructor\_build\examples_s14\script.md` |
| 21 | S17 | 2 | Measure it: golden set, scoring, LLM judge | yes, 6 Dec 2026 |  |  | Changed on 11 Dec 2026 at Ajit's request: `eval_prompt.py` and `judge.py` are starters with one function each to fill in. Dry-run corrections of 7 Dec (`DRYRUN_LOG.md`, points 1, 2, 3, 5, 9) applied to the teaching script on 11 Dec 2026. Source: `instructor\S17\source\` |
| 22 | S18 | 2 | Attack it: prompt injection, defences, output guard | yes, 6 Dec 2026 |  |  | Changed on 11 Dec 2026 at Ajit's request: helper files given complete, `branch_api.py` given with three functions to fill in. Dry-run corrections of 8 Dec not applied. Source: `instructor\S18\source\` |
| 23 | S19 | 3 | Chat state and memory | yes, 7 Dec 2026 |  |  |  |
| 24 | S20 | 3 | Function calling | yes, 8 Dec 2026 |  |  |  |
| 25 | NJ2 | extra | New-joiner catch-up 2: Python, part 1 (S3 to S5) | yes, 9 Dec 2026 |  |  | Outside the 75 |
| 26 | NJ3 | extra | New-joiner catch-up 3: Python, part 2 (S6 to S8) | yes, 10 Dec 2026 |  |  | Outside the 75 |
| 27 | S20b | 3 | Function calling II: the tool loop by hand | yes, 11 Dec 2026 |  |  |  |
| 28 | S21 | 3 | LangChain | yes, 12 Dec 2026 |  |  | Earlier-format folder in genai-agents-course |
| 29 | S22 | 3 | LiteLLM | yes, 13 Dec 2026 |  |  | Earlier-format folder in genai-agents-course |
| 30 | S23 | 3 | Serving with FastAPI and streaming (SSE) |  |  |  | Earlier-format folder in genai-agents-course |
| 31 | S23b | 3 | Gateway and Docker |  |  |  | Earlier-format folder in genai-agents-course |
| 32 | MP1 | 3 | Mini-Project 1: ShopAssist |  |  |  | Taught in class time |
| 33 | S24 | 4 | Embeddings |  |  |  | Earlier-format folder in genai-agents-course |
| 34 | S25 | 4 | Vector databases |  |  |  | Earlier-format folder in genai-agents-course |
| 35 | S26 | 4 | Production vector stores |  |  |  | Earlier-format folder in genai-agents-course |
| 36 | S27 | 4 | Hybrid search and reranking |  |  |  | Earlier-format folder in genai-agents-course |
| 37 | S28 | C1 | Consolidation I |  |  |  |  |
| 38 | S13b | 1 | Vision and multimodal input |  |  |  | Taught just before S29 |
| 39 | S29 | 5 | Chunking and ingestion pipelines |  |  |  |  |
| 40 | S30 | 5 | Grounding and routing |  |  |  |  |
| 41 | S31 | 5 | Text-to-SQL |  |  |  |  |
| 42 | S32 | 5 | RAG evaluation: eval sets and judges |  |  |  |  |
| 43 | S33 | 5 | Document AI |  |  |  |  |
| 44 | MP2 | 5 | Mini-Project 2 |  |  |  | Taught in class time |
| 45 | S34 | 6 | AI agents: the agent loop and its exits |  |  |  | Number to confirm |
| 46 | S34b | 6 | Agent from scratch II: finish, test and limit your own loop |  |  |  |  |
| 47 | S35 | 6 | AI agents (title to confirm) |  |  |  |  |
| 48 | S36 | 6 | AI agents (title to confirm) |  |  |  |  |
| 49 | S37 | 6 | AI agents (title to confirm) |  |  |  |  |
| 50 | S38 | 6 | AI agents: agent memory |  |  |  |  |
| 51 | S39 | 6 | AI agents (title to confirm) |  |  |  |  |
| 52 | S40 | 7 | Agentic AI and multi-agent systems (title to confirm) |  |  |  |  |
| 53 | S41 | 7 | Agentic AI and multi-agent systems (title to confirm) |  |  |  |  |
| 54 | S42 | 7 | Agentic AI and multi-agent systems (title to confirm) |  |  |  |  |
| 55 | S43 | 7 | Agentic AI and multi-agent systems (title to confirm) |  |  |  |  |
| 56 | MP3 | 7 | Mini-Project 3 |  |  |  | Taught in class time |
| 57 | S44 | C2 | Consolidation II |  |  |  |  |
| 58 | S45 | 8 | Model Context Protocol (title to confirm) |  |  |  |  |
| 59 | S46 | 8 | Model Context Protocol (title to confirm) |  |  |  | Number to confirm |
| 60 | S46b | 8 | MCP II: your own FastAPI service as an MCP server |  |  |  |  |
| 61 | S47 | 8 | MCP security |  |  |  |  |
| 62 | S48 | 8 | Model Context Protocol (title to confirm) |  |  |  |  |
| 63 | S49 | 9 | AI-assisted development (title to confirm) |  |  |  |  |
| 64 | S50 | 9 | AI-assisted development (title to confirm) |  |  |  |  |
| 65 | S51 | 9 | AI-assisted development (title to confirm) |  |  |  |  |
| 66 | S52 | 9 | AI-assisted development (title to confirm) |  |  |  |  |
| 67 | S53 | 10 | Evaluation, observability and LLMOps (title to confirm) |  |  |  | Number to confirm |
| 68 | S53b | 10 | Evaluating agents: trajectory checks and a test set in CI |  |  |  |  |
| 69 | S54 | 10 | Evaluation, observability and LLMOps (title to confirm) |  |  |  |  |
| 70 | S55 | 10 | Evaluation, observability and LLMOps (title to confirm) |  |  |  |  |
| 71 | S56 | 11 | Fine-tuning and small language models (title to confirm) |  |  |  |  |
| 72 | S57 | 11 | Fine-tuning and small language models (title to confirm) |  |  |  |  |
| 73 | S58 | 12 | AI security and responsible AI (title to confirm) |  |  |  |  |
| 74 | S59 | 12 | AI security and responsible AI (title to confirm) |  |  |  |  |
| 75 | S60 | 13 | Cloud AI platforms and deployment (title to confirm) |  |  |  |  |
| 76 | S61 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |
| 77 | S62 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |
| 78 | S63 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |
| 79 | S64 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |
| 80 | S65 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |
| 81 | S66 | 14 | Capstone build, hardening, mock interviews (title to confirm) |  |  |  |  |

After S66: demo day.

## Open decisions for Ajit

- [ ] Session numbers S34, S46 and S53: check against the current session list. The titles above marked "to confirm" come from the September module plan.
- [ ] A backup for `instructor/` and `student-pack/`. They have no copy outside the laptop.
- [ ] Session Studio: the build runs write the material directly and do not drive Session Studio (its program file is behind this plan and its work folder was last used on 25 November). Say if this should change.
- [ ] NJ2 and NJ3 are placed after S20 in the build order, and the checkpoint brief is adjusted in the first run. Move them if the dates need it.
