"""Keeps a record of what every LLM call costs, in costs.csv.

- log_cost(): adds one line for one call.
- spent_today(): adds up the cost of today's calls.
"""

import csv
from datetime import datetime
from pathlib import Path

from litellm import completion_cost

COSTS_FILE = Path(__file__).parent.parent / "costs.csv"
DAILY_LIMIT_USD = 0.5
HEADER = ["time", "model", "step", "tokens_in", "tokens_out", "cost_usd"]


def log_cost(step: str, response) -> None:
    """Add one line to costs.csv for one LLM call."""
    is_new = not COSTS_FILE.exists()
    with open(COSTS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(HEADER)
        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            response.model,
            step,
            response.usage.prompt_tokens,
            response.usage.completion_tokens,
            f"{completion_cost(response):.6f}",
        ])


def spent_today() -> float:
    """Return the total cost of today's LLM calls, in dollars."""
    if not COSTS_FILE.exists():
        return 0.0
    today = datetime.now().date().isoformat()
    total = 0.0
    with open(COSTS_FILE, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["time"].startswith(today):
                total += float(row["cost_usd"])
    return total
