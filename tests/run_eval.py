"""Asks the LLM every question in eval_cases.json and prints the score.

Run it with: python -m tests.run_eval
It calls the real LLM, so it costs a little. Pytest does not run it.

- is_correct(): compares what the tools found with the expected values.
- main(): asks each question, prints the answer and the final score.
"""

import json
import time
from pathlib import Path

from app.costs import spent_today
from app.llm import MODEL, ask
from app.schemas import AskResponse

CASES_FILE = Path(__file__).parent / "eval_cases.json"

# Left: the name in eval_cases.json. Right: the name in the tool results.
FIELDS = {
    "expected_station_count": "station_count",
    "expected_cell_count": "cell_count",
    "expected_stations": "stations_with_violations",
    "expected_found": "found",
}


def is_correct(case: dict, answer: str, results: list[dict]) -> bool:
    """Return True if the answer and the results are what the case expects."""
    # When the agent must refuse, the answer must say "δεν μπορώ" (I cannot).
    if case.get("expected_refused"):
        if "δεν μπορ" not in answer.lower():
            return False

    found = {}
    for result in results:
        found.update(result)  # put the results of all tools together

    for expected_name, result_name in FIELDS.items():
        if expected_name in case:
            if found.get(result_name) != case[expected_name]:
                return False

    if "expected_violations" in case:
        violations = []
        for violation in found.get("violations", []):
            violations.append({
                "cell": violation["cell"],
                "rule": violation["rule"],
                "value": violation["value"],
            })
        if violations != case["expected_violations"]:
            return False

    return True


def main() -> None:
    """Ask every question, print the answers, the score, the time and the cost."""
    with open(CASES_FILE, encoding="utf-8") as file:
        cases = json.load(file)

    correct = 0
    total_seconds = 0.0
    spent_before = spent_today()

    for case in cases:
        start = time.perf_counter()
        try:
            result = ask(case["question"])
        except Exception as error:
            # A small model can send broken tool arguments. Count it as wrong.
            result = AskResponse(answer=f"ERROR: {error}", results=[])
        seconds = time.perf_counter() - start
        total_seconds += seconds

        if is_correct(case, result.answer, result.results):
            correct += 1
            mark = "OK"
        else:
            mark = "WRONG"

        print(f"--- {case['id']} {mark}: {case['question']} ({seconds:.1f} s)")
        print(result.answer)
        print()

    cost = spent_today() - spent_before
    print(f"Model: {MODEL}")
    print(f"Score: {correct}/{len(cases)}")
    print(f"Time per question: {total_seconds / len(cases):.1f} s")
    print(f"Cost per question: ${cost / len(cases):.6f}")


if __name__ == "__main__":
    main()