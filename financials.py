import math

def forward_price(spot, interest_rate, time):
    forward = spot * math.exp(interest_rate * time)
    return round(forward, 2)


def short_pnl(positions, mtm):
    pnl = 0
    for i in range(len(positions)):
        pnl += positions[i] - mtm[i]
    return pnl