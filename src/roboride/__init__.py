"""Zero-dependency client for Roboride.cc live robotaxi coverage & airport transfer prices (CC BY 4.0)."""
from __future__ import annotations

import csv
import json
import urllib.parse
import urllib.request
from typing import Any

BASE_URL = "https://roboride.cc"
__version__ = "0.1.0"


def _fetch_text(path: str, timeout: int = 20) -> str:
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        headers={"User-Agent": f"roboride-python/{__version__}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def get_cities(timeout: int = 20) -> list[dict[str, str]]:
    """Return all tracked global robotaxi cities from https://roboride.cc/data/robotaxi-cities.csv."""
    return list(csv.DictReader(_fetch_text("/data/robotaxi-cities.csv", timeout=timeout).splitlines()))


def get_airports(timeout: int = 20) -> list[dict[str, str]]:
    """Return all tracked global airports & sourced transfer prices from https://roboride.cc/data/robotaxi-airports.csv."""
    return list(csv.DictReader(_fetch_text("/data/robotaxi-airports.csv", timeout=timeout).splitlines()))


def get_coverage(timeout: int = 20) -> dict[str, Any]:
    """Return the full structured JSON coverage snapshot from https://roboride.cc/data/robotaxi-coverage.json."""
    return json.loads(_fetch_text("/data/robotaxi-coverage.json", timeout=timeout))


def check_airport(code: str, timeout: int = 20) -> dict[str, str] | None:
    """Look up a single airport by IATA code (e.g. 'PHX', 'SFO', 'JFK', 'LHR')."""
    want = code.strip().upper()
    for row in get_airports(timeout=timeout):
        if row.get("airport_code", "").upper() == want:
            return row
    return None


def quote_ride(
    from_lat: float,
    from_lng: float,
    to_lat: float,
    to_lng: float,
    passengers: int = 1,
    timeout: int = 20,
) -> dict[str, Any]:
    """Query live street-level route distance, geofence eligibility, and operator fare estimates."""
    qs = urllib.parse.urlencode(
        {
            "fromLat": from_lat,
            "fromLng": from_lng,
            "toLat": to_lat,
            "toLng": to_lng,
            "passengers": passengers,
        }
    )
    return json.loads(_fetch_text(f"/api/rides/quote?{qs}", timeout=timeout))
