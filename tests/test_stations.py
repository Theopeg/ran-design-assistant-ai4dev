"""Tests for the search in app/stations.py.

Run: python -m pytest
"""

import pytest

from app.stations import find_cells


def test_count_stations_with_c_band():
    cells = find_cells([{"field": "band", "op": "=", "value": "N3500"}])
    stations = {cell["station"] for cell in cells}
    assert len(cells) == 20
    assert len(stations) == 16


def test_count_cells_of_one_station():
    cells = find_cells([{"field": "station", "op": "=", "value": "ST-03"}])
    assert len(cells) == 3


def test_two_conditions_mean_and():
    cells = find_cells([
        {"field": "antenna", "op": "=", "value": "ANT-AAU"},
        {"field": "height", "op": ">", "value": 25},
    ])
    assert [cell["station"] for cell in cells] == ["ST-03", "ST-05", "ST-15"]


def test_no_match_returns_empty_list():
    assert find_cells([{"field": "station", "op": "=", "value": "ST-99"}]) == []


def test_empty_tilt_does_not_crash():
    cells = find_cells([{"field": "tilt", "op": ">", "value": 12}])
    assert [cell["station"] for cell in cells] == ["ST-12"]


def test_unknown_op_gives_error():
    with pytest.raises(ValueError):
        find_cells([{"field": "tilt", "op": "?", "value": 5}])

def test_at_least_includes_the_limit():
    cells = find_cells([{"field": "height", "op": ">=", "value": 25}])
    stations = {cell["station"] for cell in cells}
    assert len(stations) == 8


def test_at_most_includes_the_limit():
    cells = find_cells([{"field": "tilt", "op": "<=", "value": 0}])
    assert [cell["station"] for cell in cells] == ["ST-03"]

def test_count_stations_with_three_cells():
    cells = find_cells([{"field": "cells_in_station", "op": "=", "value": 3}])
    stations = {cell["station"] for cell in cells}
    assert len(stations) == 8