"""Zero-dependency Python client for Roboride.cc live airport, ski transfer, and robotaxi open data (CC BY 4.0)."""
from __future__ import annotations

import csv
import io
import json
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

__version__ = "0.5.0"
BASE_URL = "https://roboride.cc"
_UA = f"roboride-python/{__version__} (+https://roboride.cc/data)"


def _get_text(path: str, timeout: int = 15) -> str:
    url = path if path.startswith("http") else f"{BASE_URL}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": _UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def get_ski_transfers(timeout: int = 15) -> Dict[str, Any]:
    """Return the full CC BY 4.0 Winter 2026-27 Alpine, Canadian & US ski airport transfer dataset."""
    return json.loads(_get_text("/data/ski-transfers.json", timeout=timeout))


def find_ski_routes(
    airport: Optional[str] = None,
    resort: Optional[str] = None,
    country: Optional[str] = None,
    timeout: int = 15,
) -> List[Dict[str, Any]]:
    """Filter verified Alpine, Canadian & US ski transfer routes by IATA airport code, resort name, or country."""
    data = get_ski_transfers(timeout=timeout)
    out: List[Dict[str, Any]] = []
    a_q = airport.strip().upper() if airport else None
    r_q = resort.strip().lower() if resort else None
    c_q = country.strip().lower() if country else None
    for row in list(data.get("alpine_routes", [])) + list(data.get("us_routes", [])):
        if a_q and str(row.get("airport", "")).upper() != a_q:
            continue
        if r_q and r_q not in str(row.get("resort", "")).lower() and r_q not in str(row.get("resort_slug", "")).lower():
            continue
        if c_q and c_q not in str(row.get("country", "United States")).lower():
            continue
        out.append(row)
    return out


def get_holiday_promo_codes(timeout: int = 15) -> Dict[str, Any]:
    """Return live verified holiday airport transfer, lounge, luggage, and eSIM reader promo codes."""
    return json.loads(_get_text("/data/holiday-promo-codes.json", timeout=timeout))


def get_robotaxi_coverage(timeout: int = 15) -> Dict[str, Any]:
    """Return live global robotaxi coverage across 45 cities and 73 airports."""
    return json.loads(_get_text("/data/robotaxi-coverage.json", timeout=timeout))


def get_airports(timeout: int = 15) -> List[Dict[str, str]]:
    """Return global airport robotaxi curbside pickup rules and transfer availability as dicts."""
    text = _get_text("/data/robotaxi-airports.csv", timeout=timeout)
    return list(csv.DictReader(io.StringIO(text)))


def get_arrival_quote(
    airport: str,
    place: str,
    date: str,
    time: str = "12:00",
    passengers: int = 2,
    bags: int = 2,
    timeout: int = 20,
) -> Dict[str, Any]:
    """Request a live flight-arrival transfer quote from Roboride.cc."""
    qs = urllib.parse.urlencode({
        "airport": airport.lower(),
        "place": place.lower(),
        "date": date,
        "time": time,
        "passengers": passengers,
        "bags": bags,
    })
    return json.loads(_get_text(f"/api/rides/arrival?{qs}", timeout=timeout))


__all__ = [
    "__version__",
    "BASE_URL",
    "get_ski_transfers",
    "find_ski_routes",
    "get_holiday_promo_codes",
    "get_robotaxi_coverage",
    "get_airports",
    "get_arrival_quote",
    "get_us_airports_2027",
    "get_conventions_2027",
    "get_mcp_manifest",
    "mcp_call",
    "get_holiday_airport_services",
    "get_ride_quote",
    "compare_airport_transfer",
]


def get_mcp_manifest(timeout: int = 15) -> Dict[str, Any]:
    """Return the Roboride.cc Streamable HTTP MCP discovery card (/.well-known/mcp.json)."""
    return json.loads(_get_text("/.well-known/mcp.json", timeout=timeout))


def mcp_call(tool_name: str, arguments: Optional[Dict[str, Any]] = None, timeout: int = 15) -> Dict[str, Any]:
    """Call a read-only tool on the public Roboride.cc MCP server (/api/mcp)."""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments or {}},
    }
    req = urllib.request.Request(
        f"{BASE_URL}/api/mcp",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "User-Agent": _UA,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_us_airports_2027(timeout: int = 15) -> Dict[str, Any]:
    """Return the CC BY 4.0 2027 US Airport Robotaxi Pickup & Transfer Price dataset (73 US airports)."""
    return json.loads(_get_text("/data/us-airport-robotaxi-2027.json", timeout=timeout))


def get_conventions_2027(timeout: int = 15) -> Dict[str, Any]:
    """Return the CC BY 4.0 Q1 2027 US Conventions Ground Transport dataset (CES, JPM, CFP, GDC, SXSW)."""
    return json.loads(_get_text("/data/conventions-2027-transfers.json", timeout=timeout))


def get_holiday_airport_services(timeout: int = 15) -> Dict[str, Any]:
    """Return live January 2027 holiday airport rail, lounge, parking, and luggage storage data (73 hubs)."""
    return json.loads(_get_text("/data/holiday-airport-services.json", timeout=timeout))


def get_ride_quote(
    from_lat: float,
    from_lng: float,
    to_lat: float,
    to_lng: float,
    passengers: int = 2,
    bags: int = 1,
    timeout: int = 20,
) -> Dict[str, Any]:
    """Request a live A-to-B road-routed robotaxi and pre-booked transfer quote from Roboride.cc."""
    qs = urllib.parse.urlencode({
        "fromLat": from_lat,
        "fromLng": from_lng,
        "toLat": to_lat,
        "toLng": to_lng,
        "passengers": passengers,
        "bags": bags,
    })
    return json.loads(_get_text(f"/api/rides/quote?{qs}", timeout=timeout))


def compare_airport_transfer(airport: str, timeout: int = 20) -> Dict[str, Any]:
    """Compare robotaxi, Uber 1.5x/2.0x surge, and fixed-fare private transfer via the public MCP endpoint."""
    return mcp_call("compare_airport_transfer_vs_rideshare", {"airport": airport.upper()}, timeout=timeout)
