# Lantern · Start here

Open **Lantern-Field-Guide.html** in your browser for the course, simulations and lesson finder. The teaching guide **AI-ML-MASTERY.md** works on its own. Copy that file into a new workspace for a from-scratch build, or extract this folder and open it in Codex to use the included examples and fixtures. Paste this message.

```text
Use AI-ML-MASTERY.md as my course brief. Read Start here, Codex handoff
and Setup. If LEARNING_LOG.md exists, resume its first unfinished day.
Otherwise start at Day 001. Read that day, the weekly demo and only the
relevant design or fixture sections. Assume I am new to programming.
Teach me the feature and terms first. Show a sample input and ask me to
predict the result. Then create the complete code in this workspace with me,
explain each new line, run it and compare actual with expected output.
Help me build and test today's Lantern feature, including a failure case.
Give me one small change to make myself. Record evidence and stop after
this lesson. Never mark an unrun integration as passed.
```

## First run

Follow Setup in the guide to activate a Python 3.12 environment. The small experiments use only the standard library. From this folder run the following.

```sh
python labs/day_001.py
python check_labs.py 1
```

Expect the two greeting lines and a passing check. To compare every included experiment with its reference output, run `python check_labs.py`. This starts a fresh Python process for each day. The checker runs local files, so keep personal experiments in separate scratch copies. Use `python workshops/rag.py --check` and `python workshops/gate.py` for two more offline demonstrations.

## What's inside

- The 180 files in `labs/` are complete experiments. `expected.json` stores their exact results. The accompanying guide explains each and defines the larger application tasks.
- `workshops/` holds five complete programs across four workshops. Read the setup and version instructions for each. The real-model path requires separate package and weight downloads.
- `fixtures/` contains the policies and 80 intent examples. Review them with Codex at the indicated lessons.
- `LEARNING_LOG.md` is the portable evidence record. Browser progress is a convenience saved locally when available. Export progress before moving devices.
- The project package, daily project tests, UI, release infrastructure and capstone are what you build during the course. Instructions are in the Markdown and HTML. The ZIP excludes installed packages, model weights and credentials.

For sharing, send the complete ZIP or just the Markdown. Extract the ZIP before running Python files. No network is needed to read the companion. External reference links require a connection.
