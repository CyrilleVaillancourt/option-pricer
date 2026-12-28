import math
from scipy.stats import norm

def d1d2(S, K, T, r, sigma):
    d1 = (math.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return d1, d2

def price(S, K, T, r, sigma, kind = "call"):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")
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
    
def delta(S, K, T, r, sigma, kind = "call"):
  
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")
      
    d1, d2 = d1d2(S, K, T, r, sigma)
    if kind == "call":
        return norm.cdf(d1)
    elif kind == "put":
        return -norm.cdf(-d1)
    else:
        raise ValueError("kind must be 'call' or 'put'")

def gamma(S, K, T, r, sigma):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")
      
    d1, d2 = d1d2(S, K, T, r, sigma)
    
    return norm.pdf(d1) / (S * sigma * math.sqrt(T))

def vega(S, K, T, r, sigma):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")
      
    d1, d2 = d1d2(S, K, T, r, sigma)

    v = S * norm.pdf(d1) * ((-math.log(S / K) - r * T) / (sigma ** 2 * math.sqrt(T)) \
                            + math.sqrt(T) / 2) - K * math.exp(-r * T) * \
                            norm.pdf(d2) * ((-math.log(S / K) - r * T) / (sigma ** 2 * math.sqrt(T)) \
                            - math.sqrt(T) / 2)
    return v


    
    