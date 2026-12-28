"""Tests for the 6 design rules in app/rules.py.

Run: python -m pytest
"""

from app.rules import (
    check_all_stations, check_azimuth, check_height, check_station, check_tilt,
)
from app.stations import find_station, load_stations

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



PLANTED_ERRORS = {
    ("ST-07", 3, "allowed_band"),
    ("ST-12", 2, "tilt_range"),
    ("ST-15", 2, "azimuth_range"),
    ("ST-18", 1, "height_range"),
    ("ST-18", 2, "antenna_band_match"),
    ("ST-20", 2, "no_empty_fields"),
    ("ST-22", 3, "antenna_band_match"),
}


def test_all_planted_errors_are_found_and_nothing_else():
    found = set()
    for station in load_stations():
        for violation in check_station(station):
            found.add((violation.station, violation.cell, violation.rule))
    assert found == PLANTED_ERRORS

def test_stations_with_violations():
    stations = {violation.station for violation in check_all_stations()}
    assert stations == {"ST-07", "ST-12", "ST-15", "ST-18", "ST-20", "ST-22"}