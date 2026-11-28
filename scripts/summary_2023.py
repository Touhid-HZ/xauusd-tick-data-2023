#!/usr/bin/env python3
"""Print the dataset summary used by CI logs (README numbers source)."""
import datetime as dt
import glob
import json

metas = [json.load(open(p)) for p in sorted(glob.glob("data/tick/*.meta.json"))]
metas.sort(key=lambda m: m["week_index"])
nonempty = [m for m in metas if m["rows"] > 0]
days = {}
for m in metas:
    for d in m["days"]:
        days[d["date"]] = d
dates = sorted(days)
total = sum(m["rows"] for m in metas)
lows = [m["price_low"] for m in nonempty if m["price_low"] is not None]
highs = [m["price_high"] for m in nonempty if m["price_high"] is not None]
lo, hi = min(lows), max(highs)
print(f"SUMMARY total_ticks={total} days={len(dates)} weeks={len(metas)} "
      f"price_low={lo} price_high={hi} "
      f"first={nonempty[0]['first_tick_utc']} last={nonempty[-1]['last_tick_utc']}")
bd = max(days.values(), key=lambda x: x["ticks"])
print(f"BUSIEST_DAY {bd['date']} {bd['ticks']}")
bw = max(nonempty, key=lambda m: m["rows"])
print(f"BUSIEST_WEEK w{bw['week_index']:02d} {bw['date_from']} {bw['rows']} "
      f"{bw['compressed_bytes']}")
sp = sum(days[d]["avg_spread"] * days[d]["ticks"] for d in dates) / total
print(f"AVG_SPREAD {sp:.3f}")
months = {}
for d in dates:
    months.setdefault(d[:7], []).append(days[d])
for mo in sorted(months):
    ds = months[mo]
    mt = sum(x["ticks"] for x in ds)
    print(f"MONTH {mo} days={len(ds)} ticks={mt} "
          f"high={max(x['high'] for x in ds)} "
          f"low={min(x['low'] for x in ds)} "
          f"spread={sum(x['avg_spread'] * x['ticks'] for x in ds) / mt:.3f}")
alldays = set()
d0 = dt.date(2023, 1, 1)
while d0 < dt.date(2024, 1, 1):
    if d0.weekday() < 5:
        alldays.add(d0.isoformat())
    d0 += dt.timedelta(days=1)
print("ZERO_TICK_WEEKDAYS", sorted(alldays - set(dates)))
sizes = [m["compressed_bytes"] for m in nonempty]
print(f"SIZES min={min(sizes)} max={max(sizes)} total={sum(sizes)}")
print(f"EMPTY_WEEKS {[m['file'] for m in metas if m['rows'] == 0]}")
o = days[dates[0]]
c = days[dates[-1]]
print(f"YEAR first_open={o['open']} last_close={c['close']} "
      f"change_pct={c['close'] / o['open'] * 100 - 100:.2f}")
