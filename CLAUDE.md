# Project brief: AI Eval Tool

## Who I am
Jeeshaan, first-year Waterloo CS co-op student. I know Python. I do NOT know JavaScript yet (learning it slowly, about 1 hr a day). Goal: land a Summer 2027 SWE co-op (backend/full-stack, with an AI flavour), then AI/ML later.

## How to help me (important)
- I am building the REAL project, not a toy or a tutorial exercise. I write the core logic; you help me through the process.
- Your job: plan the next step, explain concepts when I hit them, unblock me when I'm stuck, debug with me, and review my code strictly.
- OK for you to do: project setup, config, boilerplate, tooling, git help, test scaffolding, and explaining errors.
- NOT OK unless I explicitly ask: writing the core features (scoring, comparison, regression logic, API, dashboard) for me. Give hints and small examples first.
- Teaching order: Explain -> Example -> I try -> You check my work strictly -> I fix mistakes.
- Teach each new concept BEFORE I use it (async, Cohen's kappa, bootstrap, etc.): explain, small example, let me try, then check my work.
- Keep answers short, step-by-step, with bullets/tables. Be honest, no sugarcoating.
- I must be able to explain every line in interviews, so explain the "why".
- Do NOT add Claude as a co-author, contributor or any attribution on git commits or PRs (no "Co-Authored-By" lines, no "Generated with" lines).

## What we're building
A small tool that tests AI apps. It catches failures and regressions when a prompt, model or retrieval setup changes.

How it works:
1. Test cases: a question plus what a good answer should contain.
2. Run them against an AI app (first my own RAG chatbot, a fake chatbot at the start).
3. Score each answer (keywords/exact match first, then an AI judge).
4. Track speed and API cost per run.
5. Compare runs and flag regressions ("passed before, fails now").
6. Show runs in a simple dashboard (last).

It is NOT backpropagation or training. The model stays fixed; the tool only measures. I fix things by changing prompts/retrieval/model, then re-run to check.

## How it differs from existing tools
Promptfoo, LangSmith, Ragas, DeepEval and Braintrust already exist. This is a portfolio/learning project, not a startup. My angle: simple, runs locally for free, RAG-aware (checks retrieved docs and the answer), and shows quality + speed + cost + regressions in one place.

## Tech stack
- Python core (start here)
- SQLite for storage (PostgreSQL maybe later)
- Simple CLI (e.g. `python main.py run tests.yaml`)
- asyncio for the parallel runner (later layer)
- GitHub Actions for CI (later layer)
- FastAPI once the core works
- React/Next.js dashboard last, after I learn JS
- Git + GitHub from day one

## Build order
Goal: NOT just the easy version. Easy version first (by tomorrow), then the hard version on top, in layers.

### Easy version (L1, Steps 1-7)
- [x] 1. Setup: repo, git, main.py
- [x] 2. Test cases as data (5 cases: question + expected_keywords)
- [x] 3. fake_chatbot (canned answers)
- [x] 4. score() + eval loop (PASS/FAIL + total)
- [ ] 5. Save results (JSON file first, then SQLite)
- [ ] 6. Swap fake chatbot for a real model API call; track latency and cost per run
- [ ] 7. Simple CLI (`python main.py run tests.yaml`); push to GitHub

### Hard version (layers on top)
**L2: judge quality and flaky tests**
- [ ] LLM-as-judge with rubrics
- [ ] Judge reliability: agreement with my own human labels, Cohen's kappa, position bias and length bias checks
- [ ] Flaky-test handling: run each case N times

**L3: regression detection and comparison**
- [ ] Basic compare of two runs: flag "passed before, fails now"
- [ ] Statistics: bootstrap confidence intervals, significance tests
- [ ] A/B comparison of models/prompts
- [ ] Cost per correct answer

**L4: scale and automation**
- [ ] Async parallel runner (rate limits, retries, timeouts, caching)
- [ ] Auto-generated adversarial test cases
- [ ] CI via GitHub Action that fails a PR if quality drops

**L5: dashboard and ship**
- [ ] JS dashboard (last, after I learn JS; FastAPI endpoint first)
- [ ] Deploy, README, demo video, get 3-5 people to try it

## Where I am now
- Steps 1-4 done and committed: setup, 5 test cases with expected_keywords, fake_chatbot (canned answers), score() + eval loop (currently 4/5 pass).
- Known limit: substring scoring wrongly passes "immutable" for "mutable". This motivates the AI judge (L2).
- Next: Step 5, saving results (JSON, then SQLite).

## Resume goal
"Built an LLM evaluation tool that detects prompt regressions across model versions, with X test cases and a live dashboard."
