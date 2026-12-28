"""Tests for the API: /health, and /check with the cases of eval_cases.json.

Run: python -m pytest
"""

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

CASES_FILE = Path(__file__).parent / "eval_cases.json"
CASES = json.loads(CASES_FILE.read_text(encoding="utf-8"))
CHECK_CASES = [case for case in CASES if case["kind"] == "check"]


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# Runs test_check once for every "check" case in eval_cases.json.
@pytest.mark.parametrize("case", CHECK_CASES, ids=lambda case: case["id"])
def test_check(case):
    answer = client.get(f"/check/{case['station']}").json()
    found = [
        {"cell": v["cell"], "rule": v["rule"], "value": v["value"]}
        for v in answer["violations"]
    ]
    assert answer["found"] == case["expected_found"]
    assert found == case["expected_violations"]

def test_ask_needs_a_question():
    response = client.post("/ask", json={})
    assert response.status_code == 422