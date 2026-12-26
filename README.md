# roboride

Zero-dependency Python client for [Roboride.cc](https://roboride.cc) live open data (CC BY 4.0): **2027 US airport robotaxi pickup rules**, **73 US airports**, **13 Q1 2027 conventions** (CES 2027 Las Vegas, JPM Healthcare San Francisco, CFP National Championship Allegiant Stadium, GDC, SXSW Austin), **158 airport lounge pass hubs**, and the public read-only MCP server.

## Install

```bash
pip install roboride
```

## Quick Start (2027 US Airports & Conventions)

```python
import roboride

# 73 US airports: Waymo/Zoox/Tesla Robotaxi status, terminal doors & transfer prices
airports_2027 = roboride.get_us_airports_2027()

# 13 Q1 2027 US conventions: CES 2027 (LAS), CFP Championship (LAS), JPM (SFO), GDC (SFO), SXSW (AUS)
conventions = roboride.get_conventions_2027()

# Call live MCP tools directly
las = roboride.mcp_call("check_airport_robotaxi", {"airport": "LAS"})
```

## January 2027 5-Hub US Airport Robotaxi Matrix

| Airport | Robotaxi Status (Jan 2027) | Exact Pickup Zone & Catch | Live Hub |
| :--- | :--- | :--- | :--- |
| **Las Vegas (LAS)** | Zoox public (6am-3am); Waymo phased; Vegas Loop intermittent | Zoox T1 Level 0 (E Gates) & T3 Door 55 (carry-on cabin); Waymo T1/T3 Level 0; Zone 3 LVCC taxi flat rate $31.25 | [LAS Airport](https://roboride.cc/airports/las) · [CES 2027 Guide](https://roboride.cc/blog/ces-2027-us-airport-robotaxi-pickup-guide) |
| **Phoenix (PHX)** | Waymo 24/7 curbside (all riders) | T3 & T4 Level 1 outer curb South Door 8 + 24th/44th St Sky Train; commercial freeways paused since Nov 2026 | [PHX Airport](https://roboride.cc/airports/phx) |
| **San Francisco (SFO)** | Waymo phased (off domestic curbs) | Invite-only; AirTrain to Rental Car Center (~15 min) or Grand Hyatt valet (~10 min), or Intl Courtyard G Level 1 | [SFO Airport](https://roboride.cc/airports/sfo) |
| **Los Angeles (LAX)** | No terminal pickup | Shuttle/walk outside airport perimeter to LAX-it or Aviation/Century Metro Transit Center | [LAX Airport](https://roboride.cc/airports/lax) |
| **Austin (AUS)** | No terminal pickup | Waymo operates only inside Uber (excludes AUS trips); Tesla Robotaxi excludes AUS | [AUS Airport](https://roboride.cc/airports/aus) |

## Interactive Tools & Live Feeds
- **2027 US Airport Transfer vs Rideshare Calculator:** https://roboride.cc/airport-transfer-calculator
- **Q1 2027 US Conventions Hub (CES, CFP, JPM, GDC, SXSW):** https://roboride.cc/conventions
- **CES 2027 Las Vegas Airport to LVCC Shuttle & Transfer Timetable:** https://roboride.cc/blog/las-vegas-airport-to-convention-center-ces-shuttle
- **CFP National Championship (Jan 25, 2027) LAS to Allegiant Stadium & Hotels:** https://roboride.cc/blog/las-vegas-airport-to-allegiant-stadium-uber-taxi-shuttle
- **Pay-Per-Visit Airport Lounge Day Passes (158 hubs):** https://roboride.cc/lounges
- **Open Data & Public MCP Endpoint:** https://roboride.cc/data · https://roboride.cc/.well-known/mcp.json
