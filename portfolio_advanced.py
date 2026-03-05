# pylint: disable=missing-docstring

# TODO: start by defining a `portfolio` using a dict!

portfolio = {
    "AAPL": {"volume": 10, "strike": 154.12},
    "GOOG": {"volume": 2, "strike": 812.56},
    "TSLA": {"volume": 12, "strike": 342.12},
    "META": {"volume": 18, "strike": 209.0}
}

# print answers
print(portfolio["TSLA"]["volume"])
print(portfolio["GOOG"]["strike"])

# market dictionary
market = {
    "AAPL": 198.84,
    "GOOG": 1217.93,
    "TSLA": 267.66,
    "META": 179.06
}

# compute P&L
pnl = 0

for stock in portfolio:
    volume = portfolio[stock]["volume"]
    strike = portfolio[stock]["strike"]
    price = market[stock]

    pnl += volume * (price - strike)

print(round(pnl, 2))