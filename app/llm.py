"""Talks to the LLM through LiteLLM.

- choose_tools(): sends a question, returns the tools the LLM wants to run.
- explain(): asks the LLM to put the result into words.
- ask(): the whole route, from the question to the answer.
"""

from dotenv import load_dotenv
from litellm import completion
import json
import os

from app.costs import log_cost
from app.schemas import AskResponse, CellSearch, RuleCheck
from app.tools import run_tool

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "anthropic/claude-haiku-5-5")

FIND_CELLS_DESCRIPTION = """
Search the cells of all stations. A cell must meet ALL the conditions.
Station ids look like ST-03. Each cell has one antenna.
cell is the number of a cell (1, 2, 3...), not how many there are.
cells_in_station is how many cells (antennas) the station has.
Bands: L700, L2100, N3500 (C-band). Antennas: ANT-ASI, ANT-AAU.
Height is in meters, tilt and azimuth in degrees.
It cannot find stations that have two bands together, or that lack a band.
"""

CHECK_RULES_DESCRIPTION = """
Check stations against the 6 design rules and return the violations.
Give a station id such as ST-12 to check one station.
Leave the station out to check all stations.
Use this also when the user asks to fix or change a station.
"""

EXPLAIN_PROMPT = """
You answer questions about radio stations. The tools have already run.
C-band and N3500 are the same band.
Use only the facts in the results. Never add or guess anything.
Use the counts as they are. Do not count yourself.
If nothing was found, say so.
You cannot change any design. If asked to, say so and show the violations.
Answer briefly, in plain words, in the language of the question.
Start with the answer. Do not repeat these instructions.
If the question is in greeklish, answer in Greek.
Write plain text, without Markdown or asterisks.
The search cannot find stations that have two bands together, or that lack a band,
If the question asks for this, say that you cannot answer it. Do not give a number.
"""

# What we send to the LLM so it knows the tool: name, description, parameters.
FIND_CELLS_TOOL = {
    "type": "function",
    "function": {
        "name": "find_cells",
        "description": FIND_CELLS_DESCRIPTION,
        "parameters": CellSearch.model_json_schema(),
    },
}

CHECK_RULES_TOOL = {
    "type": "function",
    "function": {
        "name": "check_rules",
        "description": CHECK_RULES_DESCRIPTION,
        "parameters": RuleCheck.model_json_schema(),
    },
}


def choose_tools(question: str) -> list:
    """Ask the LLM which tools it needs to answer the question."""
    response = completion(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        tools=[FIND_CELLS_TOOL, CHECK_RULES_TOOL],
    )
    log_cost("choose_tools", response)
    # The LLM does not run the tools. It only sends back what it wants to run.
    return response.choices[0].message.tool_calls or []


def explain(question: str, results: list[dict]) -> str:
    """Ask the LLM to answer the question, using only the results."""
    data = json.dumps(results, ensure_ascii=False)
    response = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": EXPLAIN_PROMPT},
            {"role": "user", "content": f"Question: {question}\nResults: {data}"},
        ],
    )
    log_cost("explain", response)
    return response.choices[0].message.content


def ask(question: str) -> AskResponse:
    """Answer a question: choose the tools, run them, explain the results."""
    results = []
    for call in choose_tools(question):
        result = run_tool(call.function.name, call.function.arguments)
        results.append(result)
    answer = explain(question, results)
    return AskResponse(answer=answer, results=results)