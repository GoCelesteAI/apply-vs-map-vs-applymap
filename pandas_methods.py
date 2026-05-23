"""pandas_methods.py — apply vs map vs applymap, picked the right way.

Run:
  python pandas_methods.py
"""
import pandas as pd

df = pd.DataFrame(
  {
    "AAPL": [185.50, 186.20, 184.10],
    "MSFT": [415.30, 418.70, 414.10],
    "GOOG": [142.40, 143.10, 141.80],
  },
  index=pd.to_datetime(["2025-01-15", "2025-01-16", "2025-01-17"]),
)
df.index.name = "date"
print("=== prices ===")
print(df.to_string())
print()

# 1. Series.map — Series ONLY. Pass a dict, a Series, or a function.
tickers = pd.Series(["AAPL", "MSFT", "GOOG"])
sectors = tickers.map({"AAPL": "Tech", "MSFT": "Tech", "GOOG": "Comm"})
print("=== Series.map (dict lookup) ===")
print(sectors.to_string(index=False))
print()

# 2. Series.apply — Series too, but takes a FUNCTION (not a dict).
lower = tickers.apply(lambda s: s.lower())
print("=== Series.apply (function) ===")
print(lower.to_string(index=False))
print()

# 3. DataFrame.apply axis=0 — function gets each COLUMN as a Series.
col_std = df.apply(lambda s: s.std())
print("=== DataFrame.apply axis=0 (per column) ===")
print(col_std.round(2).to_string())
print()

# 4. DataFrame.apply axis=1 — function gets each ROW as a Series.
row_max = df.apply(lambda r: r.max(), axis=1)
print("=== DataFrame.apply axis=1 (per row) ===")
print(row_max.round(2).to_string())
print()

# 5. DataFrame.map — element-wise. The modern replacement for applymap.
formatted = df.map(lambda x: f"${x:,.2f}")
print("=== DataFrame.map (element-wise) ===")
print(formatted.to_string())
print()

# 6. applymap was REMOVED in pandas 3.0. Use DataFrame.map instead.
print(f"=== applymap (removed in pandas {pd.__version__}) ===")
try:
  _ = df.applymap(lambda x: round(x, 1))
except AttributeError as e:
  print(f"AttributeError: {e}")
  print("Fix: use df.map(...) — same signature, same behavior.")
