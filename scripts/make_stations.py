"""Creates the 25 synthetic stations and writes them to data/stations.json.

WARNING: do not run it again. It overwrites stations.json and deletes the
7 errors that were planted by hand (see data/planted_errors.md).

The random seed is fixed, so it always creates the same clean stations.
"""

import json
import random
from pathlib import Path

STATION_COUNT = 25
BANDS = ["L700", "L2100", "N3500"]
OUTPUT_FILE = Path(__file__).parent.parent / "data" / "stations.json"

random.seed(42)

stations = []

for number in range(1, STATION_COUNT + 1):
    station_id = f"ST-{number:02d}"
    height = random.randint(8, 30)
    cell_count = random.randint(1, 4)
    if station_id in ["ST-03", "ST-12"]:
        cell_count = 3

    cells = []
    for cell in range(1, cell_count + 1):
        band = random.choice(BANDS)
        if band == "N3500":
            antenna = "ANT-AAU"
        else:
            antenna = "ANT-ASI"

        cells.append({
            "cell": cell,
            "band": band,
            "azimuth": (cell - 1) * 360 // cell_count,
            "tilt": random.randint(0, 12),
            "height": height,
            "antenna": antenna,
        })

    stations.append({
        "station": station_id,
        "name": f"Radio Site {number}",
        "cells": cells,
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(stations, file, indent=2)

print(f"Wrote {len(stations)} stations to {OUTPUT_FILE}")