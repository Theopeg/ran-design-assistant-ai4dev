from app.rules import check_tilt
from app.stations import find_station


def test_tilt_error_is_found():
    violations = check_tilt(find_station("ST-12"))
    assert len(violations) == 1
    assert violations[0].cell == 2
    assert violations[0].value == 15


def test_clean_station_has_no_tilt_errors():
    assert check_tilt(find_station("ST-05")) == []