# Lantern learning log

Use the entry format in AI-ML-MASTERY.md under Codex handoff. Append an entry after each attempt. Begin with Day 001.

## Day 001 — Print your first message

- 2026-12-26, about 2 minutes of guided setup and checks so far. Status `learning`. Experiment passed and project verified. Independent practice and explanation pending.
- The learner predicted both lines exactly, in order and without quotes. Their explanation is still pending.
- Kept the supplied `labs/day_001.py` unchanged. Created `scratch/day_001.py`, `lantern/hello.py`, `tests/test_day_001.py` and empty `__init__.py` files in `lantern/` and `tests/`.
- The `py` launcher was unavailable. Used the bundled 64-bit Python 3.12.14 with `& "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m venv .venv`. Standard library only, no model. `.\.venv\Scripts\python.exe -m pip check` reported `No broken requirements found.`
- From `D:\AIML_codex_workspace`, both `.\.venv\Scripts\python.exe labs/day_001.py` and `.\.venv\Scripts\python.exe -m lantern.hello` printed the expected text exactly.

```text
Welcome to Lantern
Ask a library question.
```

- `.\.venv\Scripts\python.exe check_labs.py 1` printed both lines and `1/1 experiments passed`.
- `.\.venv\Scripts\python.exe scratch/day_001.py` with the closing quote removed on line 2 printed neither message and reported `SyntaxError: unterminated string literal (detected at line 2)` (exit 1). Restored the quote and reran successfully (exit 0).
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_001` passed. Temporarily adding `!` after `Lantern` in the app made `test_greeting` report `FAILED (failures=1)` on line one of the output. Restored the original greeting and reran the app and test. Result was `Ran 1 test` and `OK`. Verified all three Python greeting files matched.
- Resume Day 001 with the learner's own greeting in the scratch copy and their explanation of saving and rerunning. Weekly demo not due.
