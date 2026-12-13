# Global Robotaxi Service Areas, Airport Curbside Pickup Rules & Airport Transfer Prices (December 2026)

**Live interactive map & comparison engine:** [https://roboride.cc](https://roboride.cc)  
**Live auto-updating open dataset:** [https://roboride.cc/data](https://roboride.cc/data)  
**Live read-only MCP Server (AI Assistants):** `https://roboride.cc/api/mcp` ([Discovery Card](https://roboride.cc/.well-known/mcp.json) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=roboride))  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)  
**Snapshot Date:** December 13, 2026

## Dataset Summary

This open dataset compiled by **[Roboride.cc](https://roboride.cc)** tracks verified commercial autonomous ride-hailing (robotaxi) operations and airport ground-transport transfer prices across **45 global cities** (22 live commercial robotaxi markets) and **55 major airports** (8 with active autonomous airport pickup; 31 with sourced pre-booked private airport transfer sedan fares), alongside **77 detailed airport & city ground-transport guides**.

Every row is verified directly against primary operator help pages (Waymo, Tesla Robotaxi, Zoox, Apollo Go, WeRide, Verne, May Mobility), official airport authority pickup pages, municipal taxi fare cards, and published partner transfer tariffs.

## Included Files

1. `robotaxi-cities-2026.csv` — 45 cities with active operators, driverless vs. supervised modes, Waymo invite-code status, freeway eligibility, airport codes, verification dates, and canonical city comparison URLs.
2. `robotaxi-airports-transfers-2026.csv` — 55 major airports worldwide with robotaxi curb status (`curbside-live`, `sky-train-or-offsite`, `testing`, `not-available`), exact terminal/curb/AirTrain pickup locations, sourced pre-booked sedan transfer prices, and canonical airport page URLs.
3. `robotaxi-coverage-2026.json` — Complete structured JSON mirror of the live Roboride.cc open-data API.
4. `airport-transfer-guides-2026.csv` — Index of 77 verified 2026 airport-to-downtown, cruise-port, theme-park, and robotaxi traveler guides on Roboride.cc.
5. `datapackage.json` & `CITATION.cff` — Frictionless Data Package schema and citation metadata.

## Airports with Active Autonomous Pickup (December 2026)

| Airport | City | Status | Operators | Pre-Booked Sedan Transfer Benchmark |
|---|---|---|---|---|
| [PHX](https://roboride.cc/airports/phx) | Phoenix | curbside-live | waymo | See airport guide |
| [LAS](https://roboride.cc/airports/las) | Las Vegas | curbside-live | zoox;waymo | USD 33 to the Strip |
| [SJC](https://roboride.cc/airports/sjc) | San Francisco Bay Area | curbside-live | waymo | USD 71 to downtown |
| [SFO](https://roboride.cc/airports/sfo) | San Francisco Bay Area | sky-train-or-offsite | waymo | USD 64 to the city center |
| [BNA](https://roboride.cc/airports/bna) | Nashville | curbside-live | waymo | USD 110 to the city center |
| [SAT](https://roboride.cc/airports/sat) | San Antonio | curbside-live | waymo | USD 95 to the city center |
| [DXB](https://roboride.cc/airports/dxb) | Dubai | sky-train-or-offsite | apollo-go;weride | EUR 25 to the city center |
| [WUH](https://roboride.cc/airports/wuh) | Wuhan | curbside-live | apollo-go | EUR 29 to the city center |

## Major Holiday Airports: Robotaxi Status & Sourced Transfer Benchmarks (Sample)

| Airport | Airport Name | City | Robotaxi Status | Sourced Sedan Transfer (Welcome Pickups) |
|---|---|---|---|---|
| [LAX](https://roboride.cc/airports/lax) | Los Angeles International Airport | Los Angeles | not-available | USD 75 (the city center) |
| [SAN](https://roboride.cc/airports/san) | San Diego International Airport | San Diego | not-available | USD 72 (the city center) |
| [AUS](https://roboride.cc/airports/aus) | Austin-Bergstrom International Airport | Austin | not-available | USD 98 (the city center) |
| [ATL](https://roboride.cc/airports/atl) | Hartsfield-Jackson Atlanta International Airport | Atlanta | not-available | USD 67 (downtown) |
| [MIA](https://roboride.cc/airports/mia) | Miami International Airport | Miami | testing | USD 103 (the city center) |
| [IAH](https://roboride.cc/airports/iah) | George Bush Intercontinental Airport | Houston | not-available | USD 94 (the city center) |
| [DFW](https://roboride.cc/airports/dfw) | Dallas/Fort Worth International Airport | Dallas | not-available | USD 60 (the city center) |
| [MCO](https://roboride.cc/airports/mco) | Orlando International Airport | Orlando | not-available | USD 65 (the city center) |
| [DEN](https://roboride.cc/airports/den) | Denver International Airport | Denver | not-available | USD 88 (the city center) |
| [ORD](https://roboride.cc/airports/ord) | Chicago O'Hare International Airport | Chicago | not-available | USD 90 (the city center) |
| [BOS](https://roboride.cc/airports/bos) | Boston Logan International Airport | Boston | not-available | USD 94 (the city center) |
| [SEA](https://roboride.cc/airports/sea) | Seattle-Tacoma International Airport | Seattle | not-available | USD 75 (the city center) |
| [DCA](https://roboride.cc/airports/dca) | Ronald Reagan Washington National Airport | Washington, D.C. | not-available | USD 72 (downtown) |
| [IAD](https://roboride.cc/airports/iad) | Washington Dulles International Airport | Washington, D.C. | not-available | USD 110 (the city center) |
| [LGA](https://roboride.cc/airports/lga) | LaGuardia Airport | New York | not-available | USD 112 (Manhattan) |
| [EWR](https://roboride.cc/airports/ewr) | Newark Liberty International Airport | New York | not-available | USD 98 (Manhattan) |
| [AUH](https://roboride.cc/airports/auh) | Zayed International Airport (Abu Dhabi) | Abu Dhabi | testing | EUR 35 (the city center) |
| [LHR](https://roboride.cc/airports/lhr) | London Heathrow Airport | London | not-available | GBP 63 (the city center) |
| [AMS](https://roboride.cc/airports/ams) | Amsterdam Airport Schiphol | Amsterdam | not-available | EUR 52 (the city center) |
| [CDG](https://roboride.cc/airports/cdg) | Paris Charles de Gaulle Airport | Paris | not-available | EUR 69 (the city center) |

Full airport-by-airport breakdown (all 55 airports, plus transit, flat-rate taxi, rideshare, car rental, and booked private transfer options): [https://roboride.cc/airports](https://roboride.cc/airports)

## High-Demand Holiday 2026 Traveler Guides

- [Where Is Waymo Available? Every City in December 2026](https://roboride.cc/blog/where-is-waymo-available-cities-list)
- [How Much Does Waymo Cost vs Uber & Lyft?](https://roboride.cc/blog/how-much-does-waymo-cost)
- [JFK to Manhattan: Taxi Flat Fare, AirTrain, Subway & Private Transfer](https://roboride.cc/blog/jfk-to-manhattan-taxi-airtrain-subway-transfer)
- [Newark Airport (EWR) to Manhattan: Train, Bus, Taxi & Transfer](https://roboride.cc/blog/newark-airport-to-manhattan-taxi-train-bus-transfer)
- [Orlando Airport (MCO) to Walt Disney World & Universal Transfer Guide](https://roboride.cc/blog/orlando-airport-to-disney-world-universal-transfer)
- [Does Waymo Go to SFO? Pickup Spots, AirTrain & Transfers](https://roboride.cc/blog/does-waymo-go-to-sfo-airport-pickup)
- [Does Waymo Go to LAX? Terminal Pickup & Alternatives](https://roboride.cc/blog/does-waymo-go-to-lax-los-angeles-guide)
- [Las Vegas Airport (LAS) to the Strip: Taxi, Zoox, Waymo & Transfers](https://roboride.cc/blog/las-vegas-airport-to-strip-taxi-uber-shuttle-zoox-waymo)
- [Phoenix Sky Harbor (PHX) Waymo & Airport Transfer Guide](https://roboride.cc/blog/phoenix-sky-harbor-waymo-airport-guide)
- [Heathrow (LHR) to Central London: Express, Elizabeth Line, Cab & Transfer](https://roboride.cc/blog/heathrow-to-central-london-express-elizabeth-line-taxi-waymo)
- [Schiphol (AMS) to Amsterdam City Center: Train, Bus 397, Taxi & Transfer](https://roboride.cc/blog/schiphol-to-amsterdam-city-center-train-taxi-uber-robotaxi)
- [Haneda (HND) to Central Tokyo: Train, Monorail & Fixed-Fare Taxi](https://roboride.cc/blog/haneda-airport-to-tokyo-train-monorail-taxi-fare-waymo)

## Live API & MCP Server for AI Assistants

AI agents, travel assistants, and developers can query live updates without an API key:
- **Live CSVs:** `https://roboride.cc/data/robotaxi-cities.csv` and `https://roboride.cc/data/robotaxi-airports.csv`
- **Live JSON:** `https://roboride.cc/data/robotaxi-coverage.json`
- **Live Road-Route Quote API:** `https://roboride.cc/api/rides/quote?fromLat=37.7749&fromLng=-122.4194&toLat=37.6213&toLng=-122.3790`
- **MCP Endpoint (Streamable HTTP JSON-RPC 2.0):** `https://roboride.cc/api/mcp` (`check_airport_robotaxi`, `check_city_robotaxi`, `list_robotaxi_airports`, `list_robotaxi_cities`, `compare_robotaxi_operators`)
- **LLM Context Index:** `https://roboride.cc/llms.txt`

## Citation

> Roboride.cc (2026). *Global Robotaxi Service Areas, Airport Curbside Pickup Rules, and Airport Transfer Prices (December 2026)*. Creative Commons Attribution 4.0 (CC BY 4.0). https://roboride.cc/data
