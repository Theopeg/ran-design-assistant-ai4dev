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
                **cell,
            })
    return cells

def cell_matches(cell: dict, condition: dict) -> bool:
    """Return True if the cell meets one condition (field, op, value)."""
    actual = cell[condition["field"]]
    wanted = condition["value"]
    op = condition["op"]
    if op == "=":
        return actual == wanted
    if actual is None:
        return False
    if op == ">":
        return actual > wanted
    if op == "<":
        return actual < wanted
    raise ValueError(f"Unknown op: {op}")


def find_cells(conditions: list[dict]) -> list[dict]:
    """Return the cells that meet all the conditions."""
    return [
        cell for cell in load_cells()
        if all(cell_matches(cell, condition) for condition in conditions)
    ]