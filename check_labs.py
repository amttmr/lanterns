"""Run the bundled standard-library experiments and compare exact console output."""
import argparse
import difflib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, nargs="?", help="1 to 180. Omit to run all.")
    args = parser.parse_args()
    expected = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))
    if args.day is not None and not 1 <= args.day <= len(expected):
        parser.error("Use a day from 1 to 180.")
    selected = [args.day] if args.day is not None else range(1, len(expected)+1)
    problems = 0
    for n in selected:
        label = f"day_{n:03}.py"
        try:
            result = subprocess.run([sys.executable, "-I", "-X", "utf8", str(ROOT / "labs" / label)],
                                    text=True, encoding="utf-8", capture_output=True,
                                    cwd=ROOT, timeout=15)
        except subprocess.TimeoutExpired:
            print(label, "timed out")
            problems += 1
            continue
        goal = expected[n-1] + "\n"
        if result.returncode or goal != result.stdout:
            problems += 1
            print(label, "failed")
            if result.stderr:
                print(result.stderr)
            print("".join(difflib.unified_diff(goal.splitlines(True), result.stdout.splitlines(True),
                                               fromfile="expected", tofile="actual")))
        elif args.day is not None:
            print(result.stdout, end="")
    print(f"{len(selected)-problems}/{len(selected)} experiments passed")
    return int(problems > 0)

if __name__ == "__main__":
    raise SystemExit(main())
