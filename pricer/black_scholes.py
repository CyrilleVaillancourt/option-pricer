import math
from scipy.stats import norm

def d1d2(S, K, T, r, sigma):
    d1 = (math.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return d1, d2

def price(S, K, T, r, sigma, kind="call"):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, or sigma must be strictly positive")
    else:
        d1, d2 = d1d2(S, K, T, r, sigma)
        if kind == "call":
            C = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
            return C
        elif kind == "put":
            P = K * math.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
            return P
        else:
            raise ValueError("kind must be 'call' or 'put'")