# Lantern learning log

[Word revision notes](Lantern-Revision-Notes.docx) cover Days 001–005. Update this same document and the covered range whenever a day is completed, following the Codex handoff.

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

## Day 003 — Clean a question without losing the original

- 2026-12-28, about 3 minutes of guided setup and verification. Status `learning`. Experiment and project checks passed. Prediction requested. Independent practice and explanation pending.
- Expected the display to keep the capitals and the key to ignore case. Both must preserve the question mark. The two ends of the original must remain intact.
- Python 3.12.14 in `.venv`, standard library only, no model. Left `labs/day_003.py` unchanged. Created `lantern/text_preview.py`, `tests/test_day_003.py` and `scratch/day_003.py`.
- `.\.venv\Scripts\python.exe labs/day_003.py` printed `Books Due?` then `books due? 10`, matching both expected lines. `.\.venv\Scripts\python.exe check_labs.py 3` reported `1/1 experiments passed`.
- In `scratch/day_003.py`, deliberately omitting the parentheses after `strip` caused `.\.venv\Scripts\python.exe scratch/day_003.py` to report `AttributeError: 'builtin_function_or_method' object has no attribute 'casefold'` (exit 1). Restored `strip()` and reran. Both lines matched the lab.
- `.\.venv\Scripts\python.exe -m lantern.text_preview` showed original `'  Books Due?  '`, display `'Books Due?'`, key `'books due?'`, length 10. `.\.venv\Scripts\python.exe -m lantern.text_preview "books due?"` produced the same key. `.\.venv\Scripts\python.exe -m lantern.text_preview "   "` preserved the three original spaces and showed empty display and key, length 0.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_003` ran 3 tests, OK. `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_001 tests.test_day_002 tests.test_day_003` ran 6 tests, OK.
- Resume Day 003 with the learner's two-space edit in the practice file and explanation of which spaces survive and why a quotation needs its original spelling. Weekly demo not due.

## Day 003 — Clean a question without losing the original (prediction)

- 2026-12-28, under 1 minute of mentor verification. Status `learning`. Only this log changed during review.
- The learner predicted `Books Due?` then `Books Due? 10`. The first line and count were correct. The second line prints `key`, where `casefold()` changes B and D to lowercase in this example.
- `.\.venv\Scripts\python.exe labs/day_003.py` printed `Books Due?` then `books due? 10`. `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_003` passed all three tests, including the spaces-only case.
- The practice file still has one space between the words. Continue Day 003 with the two-space exercise and understanding checkpoint.

## Day 003 — Clean a question without losing the original (final review)

- 2026-12-28, under 1 minute of mentor verification. Independent practice time unknown. Status `complete`. Only this log changed during review.
- The learner explained that `strip()` removes outer whitespace, internal spaces survive, and immutable strings let the original remain intact. They identified `casefold()` as a way to prepare a search key and distinguished that key from original text for display. For a policy quotation, preserve the policy's own wording and capitalization.
- The learner predicted lowercase `python` and 6. Verified with `.\.venv\Scripts\python.exe -c "text = '  PYTHON  '; result = text.strip().casefold(); print(result); print(len(result))"`. The two print calls put the values on separate lines.
- The learner's `scratch/day_003.py` contains three internal spaces. `.\.venv\Scripts\python.exe scratch/day_003.py` printed `Books   Due?` and `books   due? 12`, matching the reported count. Kept that edit. Verified the assigned two-space case separately with `.\.venv\Scripts\python.exe -m lantern.text_preview "  Books  Due?  "`. The key retained both spaces and had length 11.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_003` ran 3 tests, OK, including the spaces-only case. Python 3.12.14, no dependency changes. Weekly demo not due. Resume at Day 004 when the learner is ready.

## Day 004 — Choose a branch with a condition

- 2026-12-28, about 2 minutes of guided work so far. Status `learning`. Experiment and project checks passed. Independent change and explanation pending.
- The learner predicted True and the request to enter a question. Trimming three spaces gives an empty string of length 0, so the first condition is true.
- Python 3.12.14 in `.venv`, standard library only. Created `lantern/validation_preview.py`, `tests/test_day_004.py` and `scratch/day_004.py`. Kept the supplied lab unchanged. No model or search service involved.
- `.\.venv\Scripts\python.exe labs/day_004.py` printed `Please enter a question.` as expected. `.\.venv\Scripts\python.exe check_labs.py 4` reported `1/1 experiments passed`.
- Removing the indentation from the first print in the scratch copy made `.\.venv\Scripts\python.exe scratch/day_004.py` report `IndentationError: expected an indented block after 'if' statement on line 3` (exit 1). Restored four spaces, reran and got the original prompt.
- Ran `.\.venv\Scripts\python.exe -m lantern.validation_preview` before and after adding the length check. The default blank prompted for a question. Adding `"  Books Due?  "` printed `Ready to search`. Adding `("a" * 501)` initially printed `Ready to search` and after the change printed `Please enter a question of 500 characters or fewer.`. Adding `("a" * 500)` printed `Ready to search`.
- `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_004` passed all 5 tests. `.\.venv\Scripts\python.exe -m unittest tests.test_day_001 tests.test_day_002 tests.test_day_003 tests.test_day_004` passed all 11 tests.
- Resume Day 004 with the learner's temporary comparison change in the application, failing test and explanation. Restore the comparison and rerun the checks. Update the Word guide when the lesson is complete. Weekly demo not due.

## Day 004 — Choose a branch with a condition (final review)

- 2026-12-28, about 2 minutes of mentor verification. Independent practice time unknown. Status `complete`.
- The learner explained that `+` adds 499 and 1, `=` assigns 500 to total and `==` compares values. They identified both Boolean values, predicted `Warm` correctly and explained why trimming whitespace comes before validation.
- The learner reported that changing `>` to `>=` made `test_exactly_500_characters` fail because 500 then triggered the warning. The mentor reproduced just that failure using `python -m unittest -v tests.test_day_004` in an isolated copy. The saved app already had the correct `> 500` condition.
- `.\.venv\Scripts\python.exe -m lantern.validation_preview ("a" * 500)` printed `Ready to search`. Replacing 500 with 501 printed `Please enter a question of 500 characters or fewer.` Padding 500 letters with a space at each end also passed.
- `.\.venv\Scripts\python.exe check_labs.py 4` reported `1/1 experiments passed`. `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_004` passed all 5 tests. `.\.venv\Scripts\python.exe -m unittest tests.test_day_001 tests.test_day_002 tests.test_day_003 tests.test_day_004` passed all 11 tests. Python 3.12.14, no dependency changes.
- Appended Day 004 to `Lantern-Revision-Notes.docx` and verified all four pages. Weekly demo not due yet. Resume at Day 005 when the learner is ready.

## Day 005 — Turn the preview into a reusable function

- 2026-12-28, about 3 minutes of guided setup and checks. Status `learning`. Prediction requested. The mentor demonstration is verified. The learner's independent work and explanation are pending.
- Expected a trimmed question with a ready message and a blank with a prompt. Each call should return one message. The caller chooses when to print it.
- Python 3.12.14, standard library only. Added `lantern/questions.py`, `lantern/demo.py`, `tests/test_day_005.py`, `scratch/day_005.py` and a comments-only exercise in `scratch/week_01.py`. Kept the original lab and earlier previews intact.
- `.\.venv\Scripts\python.exe labs/day_005.py` and `.\.venv\Scripts\python.exe -m lantern.demo` both printed `Ready | Books due?` followed by `Please enter a question.`. `.\.venv\Scripts\python.exe check_labs.py 5` reported `1/1 experiments passed`.
- In the scratch copy the mentor temporarily replaced the last return with print. `.\.venv\Scripts\python.exe scratch/day_005.py` printed an extra `None` after the first line. Restored the return, reran and verified both original lines.
- `.\.venv\Scripts\python.exe -c "from lantern.questions import preview"` succeeded silently. `.\.venv\Scripts\python.exe -m unittest -v tests.test_day_005` passed all 6 tests, including the trimmed 500-character limit, the 501-character warning, the silent import and the exact demo output. `.\.venv\Scripts\python.exe -m unittest tests.test_day_001 tests.test_day_002 tests.test_day_003 tests.test_day_004 tests.test_day_005` passed all 17 tests.

### Week 01 mentor demonstration

Fresh runs from the project root used only the literal inputs below.

```powershell
.\.venv\Scripts\python.exe -m lantern.hello
.\.venv\Scripts\python.exe -m lantern.demo
.\.venv\Scripts\python.exe -c "from lantern.questions import preview; print(preview('   ')); print(preview('  When are books due?  ')); print(preview(''))"
.\.venv\Scripts\python.exe -c "from lantern.questions import preview; print(preview('a' * 501))"
```

Combined output in command order

```text
Welcome to Lantern
Ask a library question.
Ready | Books due?
Please enter a question.
Please enter a question.
Ready | When are books due?
Please enter a question.
Please enter a question of 500 characters or fewer.
```

- Stay on Day 005. Review the learner's memory rebuild, a valid call after a failed one, their explanation of input and return value, and the difference between returning and printing. Record their evidence and update the Word guide when the lesson is complete.

## Day 005 — Week 01 independent code review

- 2026-12-29, about 2 minutes of mentor review. Status `needs review`. Independent practice time unknown. The learner defined their own `preview(question)` in `scratch/week_01.py`. Python 3.12.14, standard library only.
- The learner explained reuse, parameters and arguments, predicted 20 for two doublings of 5, and identified the 501-character input and returned warning. Clarified that `print()` returns `None` and that an early return ends the current call.
- The first `.\.venv\Scripts\python.exe scratch/week_01.py` run matched all five preview messages but omitted the two greeting lines.

```text
Please enter a question.
Ready | When does the library open?
Please enter a question.
Please enter a question of 500 characters or fewer.
Ready | Can I borrow a laptop?
```

- Directly exercised the learner's function in isolation with nine inputs, checking the returned string and that each call printed nothing. Empty text, spaces, tabs and a newline, trimmed mixed case, internal spaces, 499 characters, 500 with outer spaces, 501, and the next valid question all passed.
- `.\.venv\Scripts\python.exe -m unittest tests.test_day_001 tests.test_day_002 tests.test_day_003 tests.test_day_004 tests.test_day_005` passed 17 tests for the application. The learner's script was checked separately.
- Follow up on the two greeting lines and the explanation of why the next call can still succeed after a warning.

## Day 005 — Week 01 sign-off

- 2026-12-29, about 1 additional minute of verification. Status `complete`. Week 01 demonstration passed.
- The learner explained that the 501 letters go into the function and a length warning comes back. In their words, “return end the function. Each print function displaying the value return from preview function”. The next call receives its own question and returns the laptop preview.
- The learner added a greeting. At their request the mentor replaced only `print("Hello World!")` with the two Day 001 greeting lines. The learner's function and five calls are unchanged.
- Ran `.\.venv\Scripts\python.exe scratch/week_01.py` in Python 3.12.14. All seven lines matched the expected output in order.

```text
Welcome to Lantern
Ask a library question.
Please enter a question.
Ready | When does the library open?
Please enter a question.
Please enter a question of 500 characters or fewer.
Ready | Can I borrow a laptop?
```

- Reran the nine direct function checks. All passed, including a valid request after a warning. `.\.venv\Scripts\python.exe -m unittest tests.test_day_001 tests.test_day_002 tests.test_day_003 tests.test_day_004 tests.test_day_005` passed all 17 application tests.
- Appended the Day 005 page to `Lantern-Revision-Notes.docx`, verified prior notes were unchanged and inspected all five pages. No outstanding Week 01 checks. Resume at Day 006 when the learner is ready.
