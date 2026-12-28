"""Talks to the LLM through LiteLLM.

- choose_filters(): sends a question, returns the filters the LLM picked.
- run_search(): runs these filters with find_cells and counts the results.
- explain(): asks the LLM to put the result into words.
"""

from dotenv import load_dotenv
from litellm import completion
import json

from app.schemas import CellSearch
from app.stations import find_cells

load_dotenv()

MODEL = "anthropic/claude-haiku-5-5"

FIND_CELLS_DESCRIPTION = """
Search the cells of all stations. A cell must meet ALL the conditions.
Station ids look like ST-03. Each cell has one antenna.
Bands: L700, L2100, N3500 (C-band). Antennas: ANT-ASI, ANT-AAU.
Height is in meters, tilt and azimuth in degrees.
"""

EXPLAIN_PROMPT = """
You answer questions about radio stations. The search has already been done.
Use only the facts in the result. Never add or guess anything.
Use station_count and cell_count as they are. Do not count yourself.
If the result is empty, say that nothing was found.
Answer briefly, in plain words, in the language of the question.
If the question is in greeklish, answer in Greek.
Write plain text, without Markdown or asterisks.
"""

FIND_CELLS_TOOL = {
    "type": "function",
    "function": {
        "name": "find_cells",
        "description": FIND_CELLS_DESCRIPTION,
        "parameters": CellSearch.model_json_schema(),
    },
}


def choose_filters(question: str) -> CellSearch:
    """Ask the LLM which filters answer the question."""
    response = completion(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        tools=[FIND_CELLS_TOOL],
    )
    tool_call = response.choices[0].message.tool_calls[0]
    return CellSearch.model_validate_json(tool_call.function.arguments)


def run_search(search: CellSearch) -> dict:
    """Run the filters with find_cells and count the results."""
    conditions = [condition.model_dump() for condition in search.conditions]
    cells = find_cells(conditions)
    stations = sorted({cell["station"] for cell in cells})
    return {
        "station_count": len(stations),
        "cell_count": len(cells),
        "stations": stations,
        "cells": cells,
    }

def explain(question: str, result: dict) -> str:
    """Ask the LLM to answer the question, using only the result."""
    data = json.dumps(result, ensure_ascii=False)
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": EXPLAIN_PROMPT},
            {"role": "user", "content": f"Question: {question}\nResult: {data}"},
        ],
    )
    return response.choices[0].message.content