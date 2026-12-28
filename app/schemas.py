"""The shape of the data that the project returns (Pydantic models).

- Violation: one broken rule on one station.
- CheckResponse: the full answer of the /check endpoint.
- Condition: one filter of the search.
- CellSearch: the filters that the LLM picks for find_cells.
- RuleCheck: which station the LLM wants to check.
- AskRequest, AskResponse: the question and the answer of the /ask endpoint.

Pydantic checks the types and raises an error if a field is wrong.
"""

from typing import Literal

from pydantic import BaseModel

class Violation(BaseModel):
    """One broken design rule, found on one station."""
    station: str
    cell: int | None = None          
    rule: str
    value: float | str | None = None 
    limit: str
    severity: Literal["high", "medium", "low"]



class CheckResponse(BaseModel):
    """The answer of /check for one station."""
    station: str
    found: bool
    violations: list[Violation]
    summary: str

class Condition(BaseModel):
    """One filter of the search, e.g. height > 25."""
    field: Literal["station", "cell", "band", "azimuth", "tilt", "height", "antenna",
                   "cells_in_station"]
    op: Literal["=", ">", "<", ">=", "<="]
    value: float | str | None


class CellSearch(BaseModel):
    """The filters that the LLM picks for find_cells."""
    conditions: list[Condition]

class RuleCheck(BaseModel):
    """What the LLM asks to check. No station means all stations."""
    station: str | None = None

class AskRequest(BaseModel):
    """What the user sends to /ask."""
    question: str

class AskResponse(BaseModel):
    """What /ask sends back."""
    answer: str
    results: list[dict]