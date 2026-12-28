"""Asks the LLM every question in eval_cases.json and prints the answers.

Run it with: python -m tests.run_eval
It calls the real LLM, so it costs a little. Pytest does not run it.

- main(): asks each question, prints the answer and the seconds it took.
"""

import json
import time
from pathlib import Path

from app.llm import ask

CASES_FILE = Path(__file__).parent / "eval_cases.json"


def main() -> None:
    """Ask every question and print what came back."""
    with open(CASES_FILE, encoding="utf-8") as file:
        cases = json.load(file)

    for case in cases:
        start = time.perf_counter()
        answer = ask(case["question"])
        seconds = time.perf_counter() - start

        print(f"--- {case['id']}: {case['question']} ({seconds:.1f} s)")
        print(answer)
        print()


if __name__ == "__main__":
    main()