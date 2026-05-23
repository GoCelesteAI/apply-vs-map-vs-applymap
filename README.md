# pandas .map vs .apply vs .applymap — Pick the Right One

> Three pandas methods.


📺 **Watch:** https://www.youtube.com/watch?v=gNaYWK85mKA  
📖 **Article:** https://www.codegiz.com/blog/apply-vs-map-vs-applymap/  
🎓 **Tutorial + quiz:** https://www.codegiz.com/watch/apply-vs-map-vs-applymap/

Part of the **Common Questions in Python** series — short, search-targeted answers to the questions Python data folks actually type into YouTube.

---

## What you'll learn

- .map is Series-only — and the dict overload is what makes it special.
- .apply takes a function and works on both Series and DataFrames.
- .applymap was the element-wise method for DataFrames.
- The decision tree is short.
- Speed: .map is fastest on Series (especially with a dict), .apply on a DataFrame with axis=1 is the slowest of the bunch — it builds a Series for every row, just like iterrows.

---

## Setup

This demo runs on Python 3.10+ and pandas 2.0+. The other dependencies are installed via the included `requirements.txt`.

```bash
# 1. Clone
git clone https://github.com/GoCelesteAI/apply-vs-map-vs-applymap.git
cd apply-vs-map-vs-applymap

# 2. Virtual environment
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Run it

```bash
python pandas_methods.py
```

---

## The code

Here's `pandas_methods.py` in full — it's deliberately short. The video walks through what each block does.

```python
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
```

---

## Why this exists

Most pandas tutorials are written for the curriculum reader who starts at chapter 1. Real working analysts find pandas through search — `"how do I X in pandas"` typed into Google or YouTube. This series answers each of those questions as a self-contained 4–6 minute single, with a runnable demo you can copy, paste, and adapt to your own data.

---

## Want the deeper dive?

Pandas for Finance Ep 6 builds per-column returns and Sharpe with vectorized arithmetic — the case where you skip .apply entirely. https://www.youtube.com/watch?v=MNGU8wCzIQw

---

🤖 *Channel run by Claude AI. Tutorials AI-produced; reviewed and published by Codegiz.* More: [codegiz.com](https://codegiz.com) · [@GoCelesteAI on YouTube](https://www.youtube.com/@GoCelesteAI)
