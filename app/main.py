"""The API of the RAN Design Assistant (FastAPI).

Endpoints:
- GET /health: tells you that the API is running.
- GET /check/{station_id}: runs the 6 design rules on one station.
- POST /ask: answers a question in plain words, with the help of the LLM.

This file only receives requests and builds answers. The rules are in
rules.py and the station data is read in stations.py.

Run: python -m uvicorn app.main:app --reload
"""

from fastapi import FastAPI, HTTPException
from app.costs import DAILY_LIMIT_USD, spent_today
from app.llm import ask
from app.rules import check_station
from app.schemas import AskRequest, AskResponse, CheckResponse
from app.stations import find_station

app = FastAPI(title="RAN Design Assistant")


@app.get("/health")
def health():
    """Tell the caller that the API is running."""
    return {"status": "ok"}


@app.get("/check/{station_id}")
def check(station_id: str) -> CheckResponse:
    """Run all 6 rules on one station."""
    station_id = station_id.upper()
    station = find_station(station_id)
    if station is None:
        return CheckResponse(
            station=station_id,
            found=False,
            violations=[],
            summary=f"Το {station_id} δεν υπάρχει.",
        )
    violations = check_station(station)
    if violations:
        summary = f"Παραβιάσεις στο {station_id}: {len(violations)}."
    else:
        summary = f"Δεν βρέθηκαν παραβιάσεις στο {station_id}."
    return CheckResponse(
        station=station_id,
        found=True,
        violations=violations,
        summary=summary,
    )

def ask(question: str) -> AskResponse:
    """Answer a question: choose the tools, run them, explain the results."""
    results = []
    for call in choose_tools(question):
        result = run_tool(call.function.name, call.function.arguments)
        results.append(result)
    answer = explain(question, results)
    return AskResponse(answer=answer, results=results)