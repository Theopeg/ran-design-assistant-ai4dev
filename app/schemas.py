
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