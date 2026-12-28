"""Keeps a record of what every LLM call costs, in costs.csv.

- log_cost(): adds one line for one call.
"""

import csv
from datetime import datetime
from pathlib import Path

from litellm import completion_cost

COSTS_FILE = Path(__file__).parent.parent / "costs.csv"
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