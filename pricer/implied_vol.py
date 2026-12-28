import math
from pricer.black_scholes import price

def implied_vol(market_price, S, K, T, r, kind="call"):
        if S <= 0 or K <= 0 or T <= 0:
            raise ValueError("S, K, and T must be strictly positive")

        if kind == "call":
            lb = max(S - K * math.exp(-r * T), 0)
            
            if lb >= market_price or market_price >= S:
                raise ValueError("impossible market price")
       
        elif kind == "put":
            lb = max(K * math.exp(-r * T) - S, 0)
            ub = K * math.exp(-r * T)
            
            if lb >= market_price or market_price >= ub:
                raise ValueError("impossible market price")
       
        else:
            raise ValueError("kind must be 'call' or 'put'")
        
        low, high = 0.0001, 5
        
        while high - low > 1e-8:
            mid = (low + high) / 2
            if market_price == price(S, K, T, r, mid, kind):
                return mid
            elif market_price > price(S, K, T, r, mid, kind):
                low = mid
            else:
                high = mid
        return (low + high) / 2
            
        
        
                