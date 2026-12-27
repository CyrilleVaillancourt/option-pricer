import numpy as np
import math

def mc_price(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    rng = np.random.default_rng(seed)
    z_values = rng.standard_normal(n_paths)
    ST = S * np.exp(((r - (sigma ** 2) / 2) * T) + sigma * math.sqrt(T) * z_values)
    
    if kind == "call":
        payoff = np.maximum(ST - K, 0)
    elif kind == "put":
        payoff = np.maximum(K - ST, 0)
    else:
        raise ValueError("kind must be 'call' or 'put'")
    
    payoff = payoff * math.exp(-r * T)
    std_error = np.std(payoff, ddof = 1) / math.sqrt(n_paths)
    return np.mean(payoff), std_error
    
    
        
    