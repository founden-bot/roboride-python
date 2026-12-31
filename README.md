# roboride — January 2027 Airport Transfer & Autonomous-Ride Pricing Client

Zero-dependency Python client for **[Roboride.cc](https://roboride.cc/)** live open data (CC BY 4.0) and public read-only MCP endpoints (`POST https://roboride.cc/api/mcp` and `POST https://roboride.cc/api/mcp/rides`).

Compare **commercial autonomous robotaxis (Waymo, Zoox)**, **UberX/UberXL average vs. 1.5x–2.0x holiday surge**, **verified pre-booked fixed-fare private transfers across 138 global airports**, **airport luggage storage**, **VIP lounges & Fast Track**, and **Winter 2026–27 ski transfers** — verified **31 December 2026**.

```bash
pip install roboride
```

## Quick Start

```python
import roboride

# 1. Compare Waymo/Zoox vs. surged Uber vs. fixed private sedan at LAS (CES 2027)
las = roboride.compare_airport_transfer("LAS")

# 2. Fetch live A-to-B road-routed robotaxi & transfer quote (LAS -> LVCC)
quote = roboride.get_ride_quote(36.0840, -115.1537, 36.1317, -115.1518, passengers=2, bags=2)

# 3. Pull 2027 US airport robotaxi pickup rules, Q1 conventions & active promo codes
us_airports = roboride.get_us_airports_2027()
promos = roboride.get_holiday_promo_codes()
ski = roboride.find_ski_routes(airport="GVA", resort="Chamonix")
```

## Verified January 2027 Total-Fare Airport Comparison (Read 31 Dec 2026)

| Airport | Robotaxi Pickup Status | Uber Avg | Uber 1.5x Surge | Uber 2.0x Surge | Fixed Private Sedan From | Live Roboride Guide |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **LAS** (Las Vegas) | Zoox curbside public (6am–3am); Waymo eligible | $26 | $39.00 | $52.00 | **$33** (Welcome Pickups) | [LAS Hub](https://roboride.cc/airports/las) · [CES Guide](https://roboride.cc/blog/ces-2027-us-airport-robotaxi-pickup-guide) |
| **PHX** (Phoenix) | Waymo curbside public 24/7 (Sky Train) | $22 | $33.00 | $44.00 | **$67** (Viator) | [PHX Hub](https://roboride.cc/airports/phx) · [PHX Bags](https://roboride.cc/luggage-storage/phx) |
| **SFO** (San Francisco) | Waymo Courtyard G / AirTrain (select riders) | $47 | $70.50 | $94.00 | **$64** (Welcome Pickups) | [SFO Hub](https://roboride.cc/airports/sfo) · [SFO Bags](https://roboride.cc/luggage-storage/sfo) |
| **LAX** (Los Angeles) | Not yet at curb (Waymo citywide) | $57 | $85.50 | $114.00 | **$75** (Welcome Pickups) | [LAX Hub](https://roboride.cc/airports/lax) · [LAX Bags](https://roboride.cc/luggage-storage/lax) |
| **DEN** (Denver) | Not available (Sundance Jan 21–31) | $55 | $82.50 | $110.00 | **$88** (Welcome Pickups) | [DEN Hub](https://roboride.cc/airports/den) · [Sundance Bus vs Taxi](https://roboride.cc/blog/denver-airport-to-boulder-bus-taxi-uber-sundance) |
| **JFK** (New York) | Not available | $70+ taxi | — | — | **$99** (Welcome Pickups) | [JFK Hub](https://roboride.cc/airports/jfk) · [JFK Bags](https://roboride.cc/luggage-storage/jfk) |
| **LHR** (London Heathrow) | Not available | — | — | — | **£63** (Welcome Pickups) | [LHR Hub](https://roboride.cc/airports/lhr) |
| **CDG** (Paris CDG) | Not available | — | — | — | **€62** (Airport Transfer Portal) / **€73** (Welcome) | [CDG Hub](https://roboride.cc/airports/cdg) |
| **GVA** (Geneva Alps) | Not available | — | — | — | **€59** city / coach **€19** Chamonix | [Alps Ski Transfers](https://roboride.cc/ski-transfers) |
| **HND** (Tokyo Haneda) | Not available | — | — | — | **€73** (Airport Transfer Portal) / **€87** (Welcome) | [HND Hub](https://roboride.cc/airports/hnd) |

## Active January–June 2027 Travel Promo Codes

- **Kiwitaxi** (`Roboride`): 5% off airport & ski transfers through **2027-01-10** — [Holiday Airport Rides](https://roboride.cc/holiday-airport-rides)
- **Bounce** (`ROBORIDE`) & **Qeepl** (`ROBORIDE`): 5% off luggage storage near Waymo/Zoox pickups & airports — [Luggage Storage Directory](https://roboride.cc/luggage-storage)
- **Radical Storage** (`blog10`): 10% off luggage storage — [Luggage Storage Directory](https://roboride.cc/luggage-storage)
- **Airport.Online** (`ROBORIDE` lounges / `ROBORIDEFAST` Fast Track): 5% off through **2027-06-01** — [Airport Lounges](https://roboride.cc/lounges) · [Fast Track Study](https://roboride.cc/blog/airport-fast-track-price-by-airport-worth-it)
- **Ubigi** (`SNOWY`, 15% off to **2027-01-04**), **Yesim** (`YESIMX`, 20% off), **Airalo** (`NEWTOAIRALO15`, 15% off), **Omio** (`FIRSTTRIP10`, 10% off to **2027-03-31**) — [All Deals](https://roboride.cc/deals)

## Interactive Calculators & Open Data Links

- [2027 Airport Transfer vs. Rideshare & Robotaxi Calculator](https://roboride.cc/airport-transfer-calculator)
- [New Year & January 2027 Airport Rides Hub](https://roboride.cc/holiday-airport-rides)
- [Waymo Cost Calculator](https://roboride.cc/waymo-cost-calculator)
- [Q1 2027 US Conventions Ground Transport Guide](https://roboride.cc/conventions)
- [Open Data CSV/JSON & MCP Docs](https://roboride.cc/data) · [Codeberg 138-Airport Benchmark](https://codeberg.org/roboride/global-airport-transfer-prices-2026/src/branch/main/JANUARY-2027-TOTAL-FARE-BENCHMARK.md)
