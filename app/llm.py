"""Talks to the LLM through LiteLLM.

- choose_filters(): sends a question, returns the filters the LLM picked.
"""

from dotenv import load_dotenv
from litellm import completion

from app.schemas import CellSearch

load_dotenv()

MODEL = "anthropic/claude-haiku-5-5"
FIND_CELLS_DESCRIPTION = """
Search the cells of all stations. A cell must meet ALL the conditions.
Station ids look like ST-03. Each cell has one antenna.
Bands: L700, L2100, N3500 (C-band). Antennas: ANT-ASI, ANT-AAU.
Height is in meters, tilt and azimuth in degrees.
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