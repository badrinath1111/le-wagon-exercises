# pylint: disable=missing-docstring

aapl = [ 10, 154.12 ]
goog = [  2, 812.56 ]
tsla = [ 12, 342.12 ]
fb   = [ 18, 209.0  ]

portfolio = [ aapl, goog, tsla, fb ]
market = [198.84, 1217.93, 267.66, 179.06]
pnl = 0

for i in range(len(portfolio)):
    volume = portfolio[i][0]
    strike = portfolio[i][1]
    price = market[i]

    pnl += volume * (price - strike)

print(pnl)