"""The 6 design rules, in plain Python (no LLM, no API).

Each check_... function takes one station and returns a list of Violation.
An empty list means that no error was found.

Rules: tilt_range, height_range, azimuth_range, allowed_band,
antenna_band_match, no_empty_fields.

check_station() runs all 6 rules together. The API uses this one.
check_all_stations() does the same for every station.
"""


from app.schemas import Violation
from app.stations import load_stations

ALLOWED_BANDS = ["L700", "L2100", "N3500"]
ANTENNA_FOR_BAND = {"L700": "ANT-ASI", "L2100": "ANT-ASI", "N3500": "ANT-AAU"}
FIELDS = ["cell", "band", "azimuth", "tilt", "height", "antenna"]

def check_range(station: dict, field: str, low: int, high: int,
                rule: str, unit: str, severity: str) -> list[Violation]:
    """Return one Violation for every cell where field is outside low-high."""
    violations = []
    for cell in station["cells"]:
        value = cell[field]
        if value is None:
            continue
        if value < low or value > high:
            violations.append(Violation(
                station=station["station"],
                cell=cell["cell"],
                rule=rule,
                value=value,
                limit=f"{low}-{high}{unit}",
                severity=severity,
            ))
    return violations


def check_tilt(station: dict) -> list[Violation]:
    return check_range(
        station, field="tilt", low=0, high=12,
        rule="tilt_range", unit="°", severity="high",
    )


def check_height(station: dict) -> list[Violation]:
    return check_range(
        station, field="height", low=8, high=30,
        rule="height_range", unit=" m", severity="medium",
    )


def check_azimuth(station: dict) -> list[Violation]:
    return check_range(
        station, field="azimuth", low=0, high=359,
        rule="azimuth_range", unit="°", severity="low",
    )



def check_band(station: dict) -> list[Violation]:
    """Return one Violation for every cell with a band that is not allowed."""
    violations = []
    for cell in station["cells"]:
        band = cell["band"]
        if band is not None and band not in ALLOWED_BANDS:
            violations.append(Violation(
                station=station["station"],
                cell=cell["cell"],
                rule="allowed_band",
                value=band,
                limit=", ".join(ALLOWED_BANDS),
                severity="high",
            ))
    return violations


def check_antenna(station: dict) -> list[Violation]:
    """Return one Violation for every cell whose antenna does not fit its band."""
    violations = []
    for cell in station["cells"]:
        antenna = cell["antenna"]
        expected = ANTENNA_FOR_BAND.get(cell["band"])
        if antenna is None or expected is None:
            continue
        if antenna != expected:
            violations.append(Violation(
                station=station["station"],
                cell=cell["cell"],
                rule="antenna_band_match",
                value=antenna,
                limit=f"{expected} for {cell['band']}",
                severity="high",
            ))
    return violations


def check_empty_fields(station: dict) -> list[Violation]:
    """Return one Violation for every empty field in a cell."""
    violations = []
    for cell in station["cells"]:
        for field in FIELDS:
            if cell[field] is None:
                violations.append(Violation(
                    station=station["station"],
                    cell=cell["cell"],
                    rule="no_empty_fields",
                    value=None,
                    limit=f"{field} must be filled",
                    severity="medium",
                ))
    return violations


def check_station(station: dict) -> list[Violation]:
    """Run all 6 rules on one station."""
    return (
        check_tilt(station)
        + check_height(station)
        + check_azimuth(station)
        + check_band(station)
        + check_antenna(station)
        + check_empty_fields(station)
    )

def check_all_stations() -> list[Violation]:
    """Run all 6 rules on every station."""
    violations = []
    for station in load_stations():
        violations.extend(check_station(station))
    return violations