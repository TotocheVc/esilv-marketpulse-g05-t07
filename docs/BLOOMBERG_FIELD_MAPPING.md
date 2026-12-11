# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

- Source: `data/sample/bloomberg_reference_sample.json`
- Expected canonical reference: `data/sample/bloomberg_reference_expected.json`
- Live connectivity: not demonstrated

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

The analytical layer (`src/analytics.py`) continues to receive `AAPL` and `SP500`. Bloomberg identifiers stay at the provider boundary.

## Field mapping

Note: `observation_date`, `open_value`, `high_value`, `low_value`, `close_value`, and `volume_value` are teaching wrapper keys from the approved sample fixture, not Bloomberg LIVE field mnemonics.

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | `observation_date` | Teaching wrapper key, `YYYY-MM-DD` string |
| ticker | `canonical_ticker` (series metadata) | Application mapping: `AAPL` or `SP500` |
| open | `open_value` | Teaching wrapper key, cast to `float` |
| high | `high_value` | Teaching wrapper key, cast to `float` |
| low | `low_value` | Teaching wrapper key, cast to `float` |
| close | `close_value` | Teaching wrapper key, cast to `float` |
| volume | `volume_value` | Teaching wrapper key, cast to `int` (`0` for `SPX Index`) |

## TD10 handoff

- Access mode: `APPROVED_SAMPLE`
- Instrument identifier: `AAPL US Equity` -> canonical `AAPL`
- Benchmark identifier: `SPX Index` -> canonical `SP500`
- Date representation: ISO string `YYYY-MM-DD`
- Input structure: JSON object with top-level `series` list; each series has `role`, `canonical_ticker`, `provider_identifier`, and `observations` list
- Missing fields: none in the approved sample (`volume_value` is `0` for `SPX Index`)
- Special normalization notes: keep `canonical_ticker` from series metadata, cast OHLC to `float` and volume to `int`, and validate normalized rows against `data/sample/bloomberg_reference_expected.json`
