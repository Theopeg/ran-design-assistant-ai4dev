"""The shape of the data that the project returns (Pydantic models).

- Violation: one broken rule on one station.
- CheckResponse: the full answer of the /check endpoint.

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