from app.schemas import Violation

TILT_MIN = 0
TILT_MAX = 12


def check_tilt(station: dict) -> list[Violation]:
    """Return one Violation for every cell with tilt outside the limits."""
    violations = []
    for cell in station["cells"]:
        tilt = cell["tilt"]
        if tilt is None:
            continue
        if tilt < TILT_MIN or tilt > TILT_MAX:
            violations.append(Violation(
                station=station["station"],
                cell=cell["cell"],
                rule="tilt_range",
                value=tilt,
                limit=f"{TILT_MIN}-{TILT_MAX}°",
                severity="high",
            ))
    return violations