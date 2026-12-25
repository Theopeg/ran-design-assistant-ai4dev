from app.rules import check_tilt
from app.stations import find_station
from app.rules import check_azimuth, check_height, check_tilt

def test_tilt_error_is_found():
    violations = check_tilt(find_station("ST-12"))
    assert len(violations) == 1
    assert violations[0].cell == 2
    assert violations[0].value == 15


def test_clean_station_has_no_tilt_errors():
    assert check_tilt(find_station("ST-05")) == []



def test_height_error_is_found():
    violations = check_height(find_station("ST-18"))
    assert len(violations) == 1
    assert violations[0].cell == 1
    assert violations[0].value == 45


def test_azimuth_error_is_found():
    violations = check_azimuth(find_station("ST-15"))
    assert len(violations) == 1
    assert violations[0].cell == 2
    assert violations[0].value == 400


def test_clean_station_has_no_range_errors():
    station = find_station("ST-05")
    assert check_height(station) == []
    assert check_azimuth(station) == []