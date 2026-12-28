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

## Day 001 — Print your first message (checkpoint)

- 2026-12-27, under 1 minute of mentor verification. Independent practice time unknown. Status `needs review`.
- The learner explained that `print()` displays text in the terminal, quotes identify the text, and the old message came from the previous run. Clarified that saving updates the file and running it adds fresh output. The terminal usually keeps earlier lines.
- The learner extended the second string in `scratch/day_001.py` instead of editing the first. This demonstrated the intended single-string edit. Expected only line 2 to change. The mentor ran `.\.venv\Scripts\python.exe scratch/day_001.py` with Python 3.12.14 and both lines matched the saved strings.

```text
Welcome to Lantern
Ask a library question. I will do my best to answer it.
```

- `.\.venv\Scripts\python.exe -m lantern.hello` still printed the original two lines. `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_001` ran 1 test and returned `OK`. Prior missing-quote failure and repair remain documented above. No application or dependency changes.
- Stay on Day 001. Ask the learner to predict which greeting appears when running an unsaved edit and what happens after saving and running again.

## Day 001 — Print your first message (final review)

- 2026-12-27, under 1 minute of final verification. Status `complete`.
- With autosave off, the learner correctly predicted `Hello` before saving and `Good Morning` after saving and rerunning. In their words, “Because python will execute the saved changes only”.
- Rechecked with Python 3.12.14. Only this log changed during final review. The independent edit to the second message is intact.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_001` ran 1 test and returned `OK`. `.\.venv\Scripts\python.exe check_labs.py 1` reported `1/1 experiments passed`.
- `.\.venv\Scripts\python.exe -m lantern.hello` and `.\.venv\Scripts\python.exe scratch/day_001.py` reproduced the original and personalized outputs recorded above, respectively. The missing-quote error and wording mismatch were verified and repaired during the first attempt.
- No outstanding Day 001 checks. Weekly demo not due. Resume at Day 002 when the learner is ready.

## Day 002 — Name values and format a message

- 2026-12-27, about 2 minutes of guided work so far. Status `learning`. Experiment and project checks passed. Independent practice and explanation pending.
- The learner predicted `North desk | 3 waiting` exactly. The experiment updates the count from 2 to 3 by adding 1. The app keeps the starting count and total separate.
- Python 3.12.14 in `.venv`, standard library only. No model. Kept `labs/day_002.py` unchanged. Created `lantern/queue_preview.py`, `tests/test_day_002.py` and `scratch/day_002.py`. Added `__pycache__/` to `.gitignore`.
- Rechecked Day 001 with `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_001` (1 test, OK) and `.\.venv\Scripts\python.exe scratch/day_001.py` (personalized message intact).
- `.\.venv\Scripts\python.exe labs/day_002.py` printed `North desk | 3 waiting`. `.\.venv\Scripts\python.exe check_labs.py 2` confirmed `1/1 experiments passed`.
- Ran `.\.venv\Scripts\python.exe -m lantern.queue_preview` twice. Both runs printed `North desk | 2 at start | 1 new | 3 waiting` as expected.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_002` ran `test_text_count_fails_before_printing` and `test_two_runs_show_the_same_counts`. Both passed (2 tests, OK).
- With `starting = '2'`, `.\.venv\Scripts\python.exe scratch/day_002.py` produced no queue line and raised `TypeError: can only concatenate str (not "int") to str` on line 4 (exit 1). Restored `starting = 2` and reran. Output matched the app (exit 0).
- Resume Day 002 with the learner's zero-count exercise and explanation of why restarting the file forgets the previous total. Weekly demo not due.

## Day 002 — Name values and format a message (checkpoint)

- 2026-12-28, under 1 minute of mentor verification. Independent practice time unknown. Status `needs review`.
- The learner correctly explained variables, distinguished integer `5` from string `"5"`, and predicted `Available books: 17`. They described a restart as creating a fresh context but also thought a second execution retained the previous total.
- Independent exercise passed. The learner changed both counts to zero in `scratch/day_002.py` and preserved the calculation. With Python 3.12.14, `.\.venv\Scripts\python.exe scratch/day_002.py` printed `North desk | 0 at start | 0 new | 0 waiting` on both runs.
- Ran `.\.venv\Scripts\python.exe -m lantern.queue_preview` twice. Both printed `North desk | 2 at start | 1 new | 3 waiting`. Each launch executes the assignments again. The program saves no previous total.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_002` passed both checks, including the text-count failure case. No changes to code or dependencies during review.
- Stay on Day 002 for one prediction distinguishing updates within a run from starting the same file again.

## Day 002 — Name values and format a message (final review)

- 2026-12-28, under 1 minute of final verification. Status `complete`. Only this log changed during review.
- The learner predicted 15 then 20 on both runs and explained that running the entire program again creates a fresh context. Clarified that within a run the latest assignment supplies the value for the next calculation. Each new run executes `count = 10` again.
- Ran `.\.venv\Scripts\python.exe -c "count = 10; count = count + 5; print(count); count = count + 5; print(count)"` twice. Both runs printed 15 then 20 on separate lines.
- `.\.venv\Scripts\python.exe scratch/day_002.py` printed `North desk | 0 at start | 0 new | 0 waiting` for the learner's independent edit. `.\.venv\Scripts\python.exe check_labs.py 2` reported `1/1 experiments passed`.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_002` ran 2 tests, OK. Repeated runs matched and the text-count case raised TypeError before printing.
- Day 002 checks complete. Weekly demo not due. Resume at Day 003 when the learner is ready.
