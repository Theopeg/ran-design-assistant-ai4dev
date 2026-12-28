"""Reads the stations from data/stations.json.

- load_stations(): returns all stations.
- find_station(): returns one station by its id, or None if it does not exist.
- load_cells(): returns all cells in one flat list, each with its station id.
- find_cells(): returns the cells that meet all the given conditions.
"""

import json
from pathlib import Path

STATIONS_FILE = Path(__file__).parent.parent / "data" / "stations.json"


def load_stations() -> list[dict]:
    """Read all stations from the JSON file."""
    with open(STATIONS_FILE, encoding="utf-8") as file:
        return json.load(file)


def find_station(station_id: str) -> dict | None:
    """Return the station with this id, or None if it does not exist."""
    for station in load_stations():
        if station["station"] == station_id:
            return station
    return None

def load_cells() -> list[dict]:
    """Return all cells of all stations in one flat list."""
    cells = []
    for station in load_stations():
        for cell in station["cells"]:
            cells.append({
                "station": station["station"],
                "name": station["name"],
                "cells_in_station": len(station["cells"]),
                **cell,  # copy all the fields of the cell
            })
    return cells

def cell_matches(cell: dict, condition: dict) -> bool:
    """Return True if the cell meets one condition (field, op, value)."""
    field = condition["field"]
    op = condition["op"]
    wanted = condition["value"]
    actual = cell[field]

    if op == "=":
        return actual == wanted
    if actual is None:  # an empty field is never above or below a value
        return False
    if op == ">":
        return actual > wanted
    if op == "<":
        return actual < wanted
    if op == ">=":
        return actual >= wanted
    if op == "<=":
        return actual <= wanted
    raise ValueError(f"Unknown op: {op}")


def find_cells(conditions: list[dict]) -> list[dict]:
    """Return the cells that meet all the conditions."""
    results = []
    for cell in load_cells():
        meets_all = True
        for condition in conditions:
            if not cell_matches(cell, condition):
                meets_all = False
        if meets_all:
            results.append(cell)
    return results