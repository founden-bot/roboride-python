# roboride — Python Client for Live Robotaxi, Airport & Ski Transfer Data

Zero-dependency Python client for [Roboride.cc](https://roboride.cc) CC BY 4.0 open datasets and live flight-arrival quote endpoints:

- **Winter 2026-27 Ski Airport Transfers** (`get_ski_transfers()`): 136 verified routes across 19 Alpine, Canadian & US ski airports (GVA, ZRH, INN, SZG, LYS, TRN, GNB, CMF, MUC, MXP, VCE, VRN, BCN, YVR, DEN, EGE, SLC, JAC, RNO) to 94 ski resorts. Live quoting at [roboride.cc/ski-transfers](https://roboride.cc/ski-transfers).
- **Verified Holiday Promo Codes** (`get_holiday_promo_codes()`): Live verified airport transfer, car rental, lounge pass, and eSIM reader codes including Kiwitaxi code `Roboride` (valid through Jan 10, 2027) at [roboride.cc/deals](https://roboride.cc/deals).
- **Global Robotaxi Coverage & Airport Pickups** (`get_robotaxi_coverage()`, `get_airports()`): Waymo, Zoox, Tesla Robotaxi, Apollo Go, and WeRide geofences across 45 cities and 73 global airports.
- **Streamable HTTP MCP Server**: Connect AI assistants directly with zero authentication at `https://roboride.cc/api/mcp` (`cc.roboride/robotaxi-coverage`).

## Quickstart

```bash
pip install roboride
```

```python
import roboride

ski = roboride.get_ski_transfers()
print(len(ski["alpine_routes"]), "Alpine/CA routes;", len(ski["us_routes"]), "US routes")

gva_chamonix = roboride.find_ski_routes(airport="GVA", resort="chamonix")
promos = roboride.get_holiday_promo_codes()
```
