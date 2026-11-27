# Project brief: AI Eval Tool

## Who I am
Jeeshaan, first-year Waterloo CS co-op student. I know Python. I do NOT know JavaScript yet (learning it slowly, about 1 hr a day). Goal: land a Summer 2027 SWE co-op (backend/full-stack, with an AI flavour), then AI/ML later.

## How to help me (important)
- I am building the REAL project, not a toy or a tutorial exercise. I write the core logic; you help me through the process.
- Your job: plan the next step, explain concepts when I hit them, unblock me when I'm stuck, debug with me, and review my code strictly.
- OK for you to do: project setup, config, boilerplate, tooling, git help, test scaffolding, and explaining errors.
- NOT OK unless I explicitly ask: writing the core features (scoring, comparison, regression logic, API, dashboard) for me. Give hints and small examples first.
- Teaching order: Explain -> Example -> I try -> You check my work strictly -> I fix mistakes.
- Keep answers short, step-by-step, with bullets/tables. Be honest, no sugarcoating.
- I must be able to explain every line in interviews, so explain the "why".
- Do NOT add Claude as a co-author or contributor on any git commit (no "Co-Authored-By" lines).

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
- FastAPI once the core works
- React/Next.js dashboard last, after I learn JS
- Git + GitHub from day one

## Build order
1. Setup: repo, git, main.py
2. Test cases as data (list of dicts: question + expected_keywords)
3. A first chatbot to test: start with a small stub if I don't have an API key ready, but move to my real RAG chatbot / a real model API as soon as possible (the real thing is the goal)
4. score(answer, expected_keywords): lowercase both, all keywords must appear; loop and print PASS/FAIL and a total
5. Save results (file, then SQLite)
6. Compare two runs and flag regressions
7. Swap the fake chatbot for a real model API
8. FastAPI endpoint, AI-judge scoring, then dashboard
9. Deploy, README, demo video, get 3-5 people to try it

## Where I am now
Starting Steps 1 to 4. Check my code when I paste it.

## Resume goal
"Built an LLM evaluation tool that detects prompt regressions across model versions, with X test cases and a live dashboard."
