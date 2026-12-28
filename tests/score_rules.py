"""Prints the score of the 6 design rules.

Compares what the rules find with the 7 planted errors and counts the
errors found and the false alarms.

Run: python -m tests.score_rules
"""
from app.rules import check_station
from app.stations import load_stations
from tests.test_rules import PLANTED_ERRORS

found = set()
for station in load_stations():
    for violation in check_station(station):
        found.add((violation.station, violation.cell, violation.rule))

correct = found & PLANTED_ERRORS
missed = PLANTED_ERRORS - found
false_alarms = found - PLANTED_ERRORS

print(f"Errors found: {len(correct)}/{len(PLANTED_ERRORS)}")
print(f"False alarms: {len(false_alarms)}")

for error in sorted(missed):
    print("Missed:", error)
for error in sorted(false_alarms):
    print("False alarm:", error)