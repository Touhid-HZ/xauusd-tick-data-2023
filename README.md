# XAUUSD Tick Data 2023 — Free Gold Tick-by-Tick Historical Dataset (Full Year, CSV)

**Complete tick-by-tick historical data for spot gold (XAU/USD) for the full 2023 calendar year** — **36,416,740 real ticks** (January 1 → December 31) with UTC millisecond timestamps, bid & ask prices and volumes, extracted from **Dukascopy Bank SA's public data feed**. Free to download, pandas-ready, backtesting-ready — no signup, no paid API, no scraping required.

If you need high-resolution gold data for backtesting, quantitative research, machine learning, spread analysis or MetaTrader 5 — this repository gives you the whole of 2023 in 53 convenient weekly CSV.gz files, plus daily OHLCV aggregates, per-week statistics, verification tooling and ready-made import scripts.

![XAUUSD 2023 daily close](charts/XAUUSD_2023_daily_close.png)

> **Building a multi-year library?** The companion repositories cover
> **[2024](https://github.com/Touhid-HZ/xauusd-tick-data-2024)** (56,217,145 ticks — gold's breakout year),
> **[2025](https://github.com/Touhid-HZ/xauusd-tick-data-2025)** (71,403,972 ticks) and
> **[2026](https://github.com/Touhid-HZ/xauusd-tick-data-2026)** (auto-updated weekly).

---

## Dataset at a glance

| | |
|---|---|
| **Instrument** | XAUUSD — Spot Gold vs US Dollar (OTC) |
| **Data type** | Tick-by-tick quotes (every price update, not bars) |
| **Coverage** | 2023-01-01 → 2023-12-31 (UTC) — complete calendar year, final |
| **Total ticks** | **36,416,740** |
| **Days with data** | 309 (259 weekdays + 50 Sundays) |
| **Price range** | $1,804.80 – $2,145.56 per troy ounce (mid price) |
| **2023 performance** | +12.9% — from $1,827.80 (first tick) to $2,062.90 (year close), with the all-time high of the era ($2,145.56) struck on 2023-12-03 |
| **Timestamps** | UTC (GMT), millisecond precision, sorted |
| **Columns** | `timestamp, ask, bid, ask_volume, bid_volume` |
| **Package size** | ~280 MB compressed (53 weekly `.csv.gz` files, 0.0–10.3 MB each) |
| **Source** | Dukascopy Bank SA public data feed (bi5, decoded) |
| **License** | MIT (code & packaging); see disclaimer below |
| **Bonus** | Daily OHLCV file, per-week stats JSON, machine-readable `DATA_STATUS.json`, chart |

## Why this dataset?

- **True tick data, not 1-minute bars.** Bars hide intra-second moves, spread behaviour and quote dynamics. This is the raw feed — 36.4 million rows for 2023 alone, the same resolution professional backtesters use.
- **A complete, final calendar year.** Every trading session of 2023, January 2 through December 29 — ideal for studying the March banking scare, the October reversal and the December all-time high, and for building year-long walk-forward tests.
- **Bid AND ask with volumes.** Model realistic fills, slippage and spread costs — impossible with close-only data.
- **Millisecond UTC timestamps**, sorted, raw feed preserved (no interpolation, no deduplication), verified programmatically row by row (see [Data quality](#data-quality--verification)).
- **Human & machine friendly.** Weekly gzip CSVs that load in one `pandas.read_csv` line; `DATA_STATUS.json` + `llms.txt` give AI agents and pipelines an instant overview.
- **Reproducible.** All downloader/converter scripts are included — the exact pipeline that built this dataset runs on GitHub Actions.
- **Companion 2024/2025/2026 repositories.** Combine all four for a continuous multi-year tick history of gold's bull run.

## Repository structure

```text
xauusd-tick-data-2023/
├── README.md                        ← you are here
├── DATA_STATUS.json                 ← machine-readable coverage/totals/inventory
├── data_dictionary.md               ← full schema documentation
├── llms.txt                         ← compact summary for AI agents
├── LICENSE                          ← MIT
├── CITATION.cff                     ← citation metadata
├── CONTRIBUTING.md                  ← how to report issues / rebuild
├── charts/
│   └── XAUUSD_2023_daily_close.png  ← 2023 daily close overview chart
├── data/
│   ├── tick/
│   │   ├── XAUUSD_2023_w01.csv.gz   ← week 1: 2023-01-01 .. 2023-01-07
│   │   ├── ...                      ← one file per 7 days
│   │   ├── XAUUSD_2023_w53.csv.gz   ← final week: 2023-12-31 (header-only, 0 ticks — no session that Sunday; the 2024 session opened Jan 1 23:00 UTC)
│   │   └── XAUUSD_2023_wNN.meta.json← per-week stats sidecars
│   └── daily/
│       └── XAUUSD_2023_daily_ohlcv.csv  ← 2023 daily OHLCV (mid price)
└── scripts/
    ├── download_ticks_v2.py         ← WAF-aware pure-Python downloader (bi5 → weekly gz)
    ├── download_ticks.py            ← classic pure-Python downloader
    ├── download_weeks_node.py       ← bulk downloader via dukascopy-node
    ├── build_daily_ohlcv.py         ← rebuild daily OHLCV + DATA_STATUS.json
    ├── make_chart.py                ← re-render the overview chart
    ├── verify_data.py               ← integrity checker (all files, all rows)
    ├── run_passes_ci.sh             ← the GitHub Actions build loop
    ├── examples/
    │   ├── load_and_resample.py     ← pandas quickstart: ticks → 1-min candles
    │   └── convert_to_parquet.py    ← CSV.gz → fast Parquet dataset
    └── metatrader/
        ├── ImportXAUUSDTicks.mq5    ← MT5 custom-symbol tick importer
        ├── prepare_csv.py           ← merge weeks into one MT5-ready CSV
        └── README.md                ← step-by-step MetaTrader guide
```

## Data schema

Every weekly file has the identical header:

```csv
timestamp,ask,bid,ask_volume,bid_volume
2023-01-02 23:00:04.270,1828.763,1826.837,0.000440,0.000440
2023-01-02 23:00:04.594,1828.763,1826.937,0.000440,0.000440
2023-01-02 23:00:04.745,1828.763,1826.827,0.000440,0.000440
```

| Column | Meaning | Notes |
|---|---|---|
| `timestamp` | Quote time, **UTC**, `YYYY-MM-DD HH:MM:SS.mmm` | millisecond precision, sorted ascending |
| `ask` | Best ask, USD per troy ounce | 3 decimals; `ask ≥ bid` on every row |
| `bid` | Best bid, USD per troy ounce | 3 decimals |
| `ask_volume` | Ask-side volume, **millions of units** | Dukascopy convention: `0.000450` = 450 units |
| `bid_volume` | Bid-side volume, **millions of units** | indicative feed activity, not exchange contracts |

Full details, sidecar formats and provenance: [data_dictionary.md](data_dictionary.md).

## Quick start (Python / pandas)

```python
import pandas as pd

# one week of 2023
df = pd.read_csv(
    "data/tick/XAUUSD_2023_w05.csv.gz",
    parse_dates=["timestamp"],
    date_format="%Y-%m-%d %H:%M:%S.%f",
)
print(len(df), df.head())

# spread & mid price
df["spread"] = df["ask"] - df["bid"]
df["mid"]    = (df["ask"] + df["bid"]) / 2

# resample ticks to 1-minute OHLC candles
ohlc = df.set_index("timestamp")["mid"].resample("1min").ohlc()
```

Streaming the whole year without loading 36M rows at once:

```python
import glob, pandas as pd

for path in sorted(glob.glob("data/tick/XAUUSD_2023_w*.csv.gz")):
    for chunk in pd.read_csv(path, chunksize=2_000_000):
        ...  # process chunk
```

More examples: [scripts/examples/](scripts/examples/) — including a
Parquet converter that loads ~5× faster than CSV.

## Getting the data

| Method | Command / link |
|---|---|
| Clone everything (~280 MB of data) | `git clone https://github.com/Touhid-HZ/xauusd-tick-data-2023.git` |
| Single zip, one click (no git) | [Releases](../../releases) → `XAUUSD_tick_data_2023-01-01_2023-12-31.zip` |
| Individual weeks | `wget https://raw.githubusercontent.com/Touhid-HZ/xauusd-tick-data-2023/main/data/tick/XAUUSD_2023_w01.csv.gz` |
| Daily OHLCV only (small) | `data/daily/XAUUSD_2023_daily_ohlcv.csv` |

## Import into MetaTrader 5

The included MQL5 script builds a **custom symbol** (e.g. `XAUUSD_T2023`) and
streams the ticks in via `CustomTicksAdd`, so you can chart 2023 gold or
run the Strategy Tester in *"Every tick based on real ticks"* mode.

```bash
python scripts/metatrader/prepare_csv.py   # merge weeks -> one plain CSV
# copy it to <MT5 data folder>\MQL5\Files\, then run ImportXAUUSDTicks.mq5
```

Full guide: [scripts/metatrader/README.md](scripts/metatrader/README.md).

## Statistics — XAUUSD tick data by month (2023)

| Month | Days | Ticks | High ($) | Low ($) | Avg spread ($) |
|---|---:|---:|---:|---:|---:|
| 2023-01 | 26 | 3,610,063 | 1,949.29 | 1,824.09 | 0.34 |
| 2023-02 | 24 | 3,236,027 | 1,959.79 | 1,804.80 | 0.35 |
| 2023-03 | 27 | 4,462,318 | 2,009.86 | 1,809.41 | 0.34 |
| 2023-04 | 24 | 2,957,363 | 2,048.73 | 1,949.79 | 0.35 |
| 2023-05 | 27 | 3,933,656 | 2,080.41 | 1,932.09 | 0.33 |
| 2023-06 | 26 | 3,091,988 | 1,983.48 | 1,893.09 | 0.34 |
| 2023-07 | 26 | 2,760,284 | 1,987.56 | 1,902.68 | 0.34 |
| 2023-08 | 27 | 2,373,606 | 1,964.76 | 1,884.90 | 0.33 |
| 2023-09 | 25 | 1,892,643 | 1,953.08 | 1,846.35 | 0.31 |
| 2023-10 | 27 | 2,841,307 | 2,009.55 | 1,810.45 | 0.33 |
| 2023-11 | 26 | 2,491,773 | 2,052.05 | 1,931.70 | 0.33 |
| 2023-12 | 24 | 2,765,712 | 2,145.56 | 1,973.12 | 0.34 |
| **Total** | **309** | **36,416,740** | **2,145.56** | **1,804.80** | — |

Extra facts computed from the data:

- 2023 in one line: opened at **$1,827.80**, survived the March banking scare, ground down to the year's low of **$1,804.80** (2023-02-28), then rallied through Q4 to the era's all-time high **$2,145.56** (2023-12-03) — closing the year at **$2,062.90** (+12.9%).
- Busiest month: **2023-03** with 4,462,318 ticks.
- Busiest trading day: **2023-03-13** with 307,957 ticks.
- Busiest week: **w11** (2023-03-12 …) with 1,347,659 ticks — the largest weekly file (10.3 MB).
- Average density: ~117,854 ticks per trading day (≈ 1.4 ticks per second, around the clock).
- Zero-tick weekdays in 2023 (market holidays): 2023-04-07. January 1 (a Sunday) produced no ticks at all; the year's first quote is on January 2, and 2023-03-13 was the single most active session.
- Average bid-ask spread across the year: **$0.34** per ounce.
- 2023-12-31 (Sunday) saw no trading session — the last ticks of 2023 are on 2023-12-29, and the 2024 session opened January 1 23:00 UTC (see the 2024 companion repository).
- Daily OHLCV aggregates: [data/daily/XAUUSD_2023_daily_ohlcv.csv](data/daily/XAUUSD_2023_daily_ohlcv.csv).

## Data quality & verification

- **Full-file integrity check** (`scripts/verify_data.py`): all 53 files,
  all 36,416,740 rows — schema, monotonic timestamps, `ask ≥ bid`,
  price bounds, non-negative volumes, row counts vs sidecars: **0 problems**.
  The check ran as part of the GitHub Actions build that produced this dataset
  and can be re-run at any time from the Actions tab.
- **No gaps**: every weekday except the holidays listed above has ticks;
  Sundays resume at the regular ~22:00 UTC spot-gold open (the first few
  Sunday hours are thin or empty).
- Raw feed is preserved as-is: no interpolation, no deduplication, no
  gap-filling. Identical millisecond timestamps can and do occur — that is
  genuine feed behaviour, not duplication.

## How the data was built (fully reproducible)

1. Hourly `.bi5` tick archives are fetched from Dukascopy's public feed
   (`https://datafeed.dukascopy.com/datafeed/XAUUSD/...`).
2. Each `.bi5` is LZMA-decompressed into 20-byte big-endian records
   (`ms_offset, ask×1000, bid×1000, ask_vol_m, bid_vol_m`).
3. Rows are re-timestamped to UTC ISO format, grouped into 7-day chunks and
   written as gzip CSVs with stats sidecars.
4. The whole pipeline (download → daily OHLCV → chart → verification →
   release zip) runs on GitHub Actions via
   [`.github/workflows/build-dataset.yml`](.github/workflows/build-dataset.yml) —
   exactly the run that produced the files in this repository.

The equivalent one-liner for a single range (what this repo automates):

```bash
npx dukascopy-node -i xauusd -from 2023-01-01 -to 2023-02-01 -t tick -f csv -v
```

Run `python scripts/download_weeks_node.py --from 2023-01-01 --to 2024-01-01` to
reproduce the full year, or `python scripts/download_ticks_v2.py` for the
dependency-light pure-Python path (WAF-aware, resumable).

## A final, immutable dataset

2023 is a closed calendar year — **this repository will not change**. The data
files here are final, and `DATA_STATUS.json` documents the exact coverage and
totals. A [GitHub Action](.github/workflows/validate-data.yml) can re-run the
integrity checker on demand from the Actions tab.

For the following years see the companion repositories:
**[2024](https://github.com/Touhid-HZ/xauusd-tick-data-2024)**,
**[2025](https://github.com/Touhid-HZ/xauusd-tick-data-2025)**,
**[2026](https://github.com/Touhid-HZ/xauusd-tick-data-2026)** (auto-updated).

## FAQ

**Is this really free XAUUSD tick data?**
Yes — the repository (data + scripts) is usable under the MIT license for research, education and personal use. The underlying quotes originate from Dukascopy Bank SA's public feed; see the disclaimer below.

**What exactly is tick data?**
One row per quote update of the market — every change of best bid/ask. Compared to 1-minute bars (≈ 100k rows/year) this dataset has **36.4 million rows for 2023**, capturing every intra-second move, spread widening and microstructure detail.

**Which period is covered?**
The complete calendar year **2023** — January 1 through December 31, 36,416,740 ticks, 309 trading days. The dataset is final and will not change. For 2024–2026, see the companion repositories above.

**What timezone are the timestamps in?**
UTC (GMT), including milliseconds. The daily OHLCV file uses UTC dates too (the trading day ends at ~22:00 UTC when spot gold pauses for the daily break).

**Is this the same gold price as TradingView / my broker shows?**
Close but not identical. This is Dukascopy's OTC spot gold feed. Broker feeds and COMEX futures (GC) can differ by a few dollars/cents and in tick timing. For gold-strategy backtesting on XAUUSD CFDs, an OTC spot feed like this is the right reference.

**How do I convert ticks to 1-minute or 1-hour OHLC bars?**
See the quick start above (`resample("1min").ohlc()`) or `scripts/examples/load_and_resample.py`. Prebuilt daily bars are included.

**Can I use it with MetaTrader 4/5?**
Yes for MT5 — the included `ImportXAUUSDTicks.mq5` creates a custom symbol with real ticks (guide: `scripts/metatrader/README.md`). MT4 has no tick-import API; convert to bars instead.

**How big is the download? Which file should I get?**
Each weekly `.csv.gz` is 0.0–10.3 MB (~280 MB for the whole year). Grab only the weeks you need, or the single full-year zip from the [Releases](../../releases) page.

**Why do some ticks share the same timestamp?**
Genuine feed behaviour: several quote updates can land in the same millisecond. Nothing was deduplicated — raw feed is preserved.

**What about volumes — are they real traded volume?**
They are Dukascopy's indicative per-side volumes (millions of units), typical for OTC feeds — activity/liquidity proxies, not exchange-traded contract volumes.

**How was the data verified?**
A full integrity sweep of every file and every row runs inside the build workflow — see [Data quality](#data-quality--verification).

**Why 2023 specifically?**
2023 is a fascinating year for gold microstructure: the March regional-bank stress, the September–October drawdown to the cycle low, and the December run to a fresh all-time high. Combined with the 2024–2026 companions it gives you one continuous, regime-rich tick history.

## XAUUSD tick data — alternatives comparison

| Source | Resolution | Bid+Ask | Volumes | Format | Effort |
|---|---|---|---|---|---|
| **This repo** | tick (ms) | yes | yes | CSV.gz, Parquet-convertible, MT5 | clone & read |
| Dukascopy (manual) | tick (ms) | yes | yes | bi5 binary (needs decoding) | high |
| dukascopy-node (CLI) | tick (ms) | yes | yes | CSV (one big file, raw epochs) | medium |
| HistData.com | 1 minute | bid only | no | CSV/ZIP per month | medium |
| Yahoo Finance / stooq | 1 day | close only | partial | CSV | trivial |
| TradingView export | 1 second+ | no | no | CSV, manual | medium |
| Paid vendors (TickData, etc.) | tick | yes | yes | various | paid |

## Related repositories

- **[xauusd-tick-data-2024](https://github.com/Touhid-HZ/xauusd-tick-data-2024)** — the same dataset for 2024 (56,217,145 ticks): gold's breakout year, complete and immutable.
- **[xauusd-tick-data-2025](https://github.com/Touhid-HZ/xauusd-tick-data-2025)** — the same dataset for 2025 (71,403,972 ticks): the +74% melt-up year, complete and immutable.
- **[xauusd-tick-data-2026](https://github.com/Touhid-HZ/xauusd-tick-data-2026)** — the same dataset for 2026 (78.9M+ ticks so far), auto-updated every week via GitHub Actions.

## Attribution & disclaimer

- **Data source:** Dukascopy Bank SA — public historical data feed
  (`datafeed.dukascopy.com`). This repository is an independent, reproducible
  packaging of that public feed.
- The dataset is provided **as-is** for research, education and personal use,
  without any warranty of accuracy or fitness for trading decisions.
- Nothing here is investment advice. Trading gold (XAUUSD) involves
  substantial risk.

> ⭐ **Enjoying this dataset? Give this repository a star!**
> Free, verified, tick-by-tick gold data takes hours to fetch, decode and validate —
> and it's all here for nothing. One click from you helps other traders and
> researchers discover it in GitHub search, and it keeps the series alive. Thank you!

## License

Code, packaging and documentation: **[MIT](LICENSE)**.
Market data belongs to its original source and is redistributed here in good
faith from a publicly accessible feed for research purposes.

---

**Found this useful?** ⭐ Star the repo — it helps other people searching for
*free XAUUSD tick data*, *gold historical data download*, *XAUUSD 2023 data*
and *gold backtesting data* find it too. Issues and PRs are welcome!
