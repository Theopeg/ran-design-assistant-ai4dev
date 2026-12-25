from app.schemas import Violation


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
    return check_range(station, "tilt", 0, 12, "tilt_range", "°", "high")


def check_height(station: dict) -> list[Violation]:
    return check_range(station, "height", 8, 30, "height_range", " m", "medium")


def check_azimuth(station: dict) -> list[Violation]:
    return check_range(station, "azimuth", 0, 359, "azimuth_range", "°", "low")