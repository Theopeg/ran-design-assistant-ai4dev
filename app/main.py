from fastapi import FastAPI

from app.rules import check_station
from app.schemas import CheckResponse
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