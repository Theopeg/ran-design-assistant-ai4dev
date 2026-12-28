"""Reads the stations from data/stations.json.

- load_stations(): returns all stations.
- find_station(): returns one station by its id, or None if it does not exist.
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