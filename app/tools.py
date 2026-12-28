"""The tools that the LLM can ask for. Plain Python, no LLM here.

- run_search(): finds the cells that match the filters, and counts them.
- run_check(): runs the 6 design rules on one station or on all of them.
- run_tool(): runs the tool that the LLM asked for, by its name.
"""

from app.rules import check_all_stations, check_station
from app.schemas import CellSearch, RuleCheck
from app.stations import find_cells, find_station


def run_search(search: CellSearch) -> dict:
    """Find the cells that match the filters, and count them."""
    conditions = [condition.model_dump() for condition in search.conditions]
    cells = find_cells(conditions)
    stations = sorted({cell["station"] for cell in cells})  # each station once
    return {
        "conditions": conditions,
        "station_count": len(stations),
        "cell_count": len(cells),
        "stations": stations,
        "cells": cells,
    }


def run_check(check: RuleCheck) -> dict:
    """Run the 6 rules on one station, or on all if no station is given."""
    if check.station is None:
        checked = "all stations"
        violations = check_all_stations()
    else:
        checked = check.station.upper()
        station = find_station(checked)
        if station is None:
            return {"checked": checked, "found": False}
        violations = check_station(station)

    stations = sorted({violation.station for violation in violations})
    return {
        "checked": checked,
        "found": True,
        "violation_count": len(violations),
        "stations_with_violations": stations,
        "violations": [violation.model_dump() for violation in violations],
    }

def run_tool(name: str, arguments: str) -> dict:
    """Run the tool that the LLM asked for."""
    if name == "find_cells":
        return run_search(CellSearch.model_validate_json(arguments))
    if name == "check_rules":
        return run_check(RuleCheck.model_validate_json(arguments))
    raise ValueError(f"Unknown tool: {name}")