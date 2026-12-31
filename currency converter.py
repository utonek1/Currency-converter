#Currency converter using yahoo finance API

import yfinance as yf

data = yf.download("EURUSD=X", start="2026-12-30", end="2026-12-31")

print(data.head())