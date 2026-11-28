# AI Eval Tool

A test harness for LLM apps. You write test cases (a question plus what a good answer must contain), run them against a chatbot, and get a pass/fail score. The goal is to catch regressions when a prompt, model or retrieval setup changes: "this passed yesterday, it fails today."

**Status: early work in progress.** The core loop works against a fake chatbot. Real model support, saved runs and regression detection are next.

## What works today

- Test cases defined as data: a question and `expected_keywords`
- A stand-in chatbot with canned answers (so the scorer can be tested without an API key)
- Keyword scoring: an answer passes only if every expected keyword appears in it
- A runner that prints PASS/FAIL per case and a total

```
$ python3 main.py
PASS: What is the capital of France?
PASS: What is 2 + 2?
FAIL: Explain what a database index is.
PASS: What does HTTP status code 404 mean?
PASS: What is the difference between a list and a tuple in Python?
4/5 passed
```

Known limitation: scoring is a plain substring check, so "immutable" also matches the keyword "mutable". Word-boundary matching is on the roadmap.

## Run it

No dependencies, Python 3 only.

```bash
git clone https://github.com/JeeshaanBakshi/ai-eval-tool.git
cd ai-eval-tool
python3 main.py
```

## Roadmap

- [x] Test cases as data
- [x] Fake chatbot and keyword scorer
- [ ] Save each run's results (JSON, then SQLite)
- [ ] Compare two runs and flag regressions
- [ ] Swap the fake chatbot for a real model API
- [ ] AI-judge scoring for answers that keywords can't grade
- [ ] Track latency and API cost per run
- [ ] Run test cases in parallel, with retries and caching
- [ ] API (FastAPI) and a small dashboard
- [ ] Run it on my RAG project ([rag-retrieval](https://github.com/JeeshaanBakshi/rag-retrieval))

## How it differs from existing tools

Promptfoo, LangSmith, Ragas and DeepEval already exist. This is a learning and portfolio project built from scratch to understand how evaluation works. The aim is something that runs locally for free and shows quality, speed, cost and regressions in one place.

## Author

Jeeshaan Bakshi · [Portfolio](https://jeeshaanbakshi.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/jeeshaan-bakshi-01a8a2229/)
