# MarketPulse - G05 T07

MarketPulse answers one question: **is Apple beating the market?**

It loads daily prices for one instrument and one benchmark, compares them over the same dates, and shows the same result in the terminal and in a Dash dashboard.

| | |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Period | 1 month |
| Interval | Daily |
| Final provider | **Bloomberg stage - APPROVED_SAMPLE** |

`APPROVED_SAMPLE` means the prices come from the teaching file supplied with the course. They are not live Bloomberg data, and no live connection was demonstrated.

## Install

You need Python 3 and Git. Commands are for Linux, WSL or Codespaces.

```bash
git clone https://github.com/TotocheVc/esilv-marketpulse-g05-t07.git
cd esilv-marketpulse-g05-t07
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

Run both commands from the repository root.

**Terminal**

```bash
python src/main.py
```

Expected values with the approved sample:

```text
AAPL return : +6.48%
SP500 return : +2.15%
Relative performance : +4.33 percentage points
```

**Dashboard**

```bash
python src/dashboard.py
```

Open http://127.0.0.1:8050. In Codespaces, open port 8050 from the Ports tab. Press `Ctrl+C` to stop the server.

## How it works

```text
provider -> canonical rows -> analytics.py -> build_market_snapshot() -> terminal and dashboard
```

| File | Role |
|---|---|
| `src/providers/bloomberg_provider.py` | Loads the approved sample and converts it to canonical rows (final provider) |
| `src/providers/yahoo_provider.py` | Yahoo Finance provider from TD08, kept but not used by the final run |
| `src/analytics.py` | Date alignment, period return, base 100, relative performance |
| `src/main.py` | Builds the shared snapshot and prints it |
| `src/dashboard.py` | Displays the snapshot, with no calculation of its own |

The Bloomberg field mapping is in [docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).

## Known limits

- The final run works offline. Installing the packages needs an Internet connection.
- `LIVE` mode is not implemented: it needs the authorized Bloomberg environment.
- The Yahoo provider needs an Internet connection, and `yfinance` is not an official Yahoo API.

## Team and evidence

Members are listed in [TEAM.md](TEAM.md). Each student stores checkpoint evidence in `evidence/checkpoint-a`, `-b` and `-c`, under their GitHub username. The rules are in [docs/04_CHECKPOINTS_AND_EVIDENCE.md](docs/04_CHECKPOINTS_AND_EVIDENCE.md).

Course: MESIFI472326 - Python, Git, Linux (ESILV A4, 2026-2027)
