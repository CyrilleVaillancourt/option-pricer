import numpy as np
import math

def mc_price(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")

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

def mc_price_antithetic(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")

    n_pairs = n_paths // 2
    
    rng = np.random.default_rng(seed)
    z_pairs = rng.standard_normal(n_pairs)
    
    ST_up = S * np.exp(((r - (sigma ** 2) / 2) * T) + sigma * math.sqrt(T) * z_pairs)
    ST_down = S * np.exp(((r - (sigma ** 2) / 2) * T) + sigma * math.sqrt(T) * z_pairs *-1)
    
    if kind == "call":
        payoff_up = np.maximum(ST_up - K, 0)
        payoff_down = np.maximum(ST_down - K, 0)
    elif kind == "put":
        payoff_up = np.maximum(K - ST_up, 0)
        payoff_down = np.maximum(K - ST_down, 0)
    else:
        raise ValueError("kind must be 'call' or 'put'")
    
    payoff_up = payoff_up * math.exp(-r * T)
    payoff_down = payoff_down * math.exp(-r * T)
    
    pair_avg = (payoff_up + payoff_down) / 2
    
    std_error = np.std(pair_avg, ddof = 1) / math.sqrt(n_pairs)

    return np.mean(pair_avg), std_error

def percentage_reduction_with_antithetic(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    _, se_plain = mc_price(S, K, T, r, sigma, n_paths, kind, seed)
    _, se_anti = mc_price_antithetic(S, K, T, r, sigma, n_paths, kind, seed)
    print((1 - se_anti / se_plain) * 100, "% reduction")

def mc_price_control(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T, and sigma must be strictly positive")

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
    
    stock = ST * math.exp(-r * T)
    beta = np.cov(payoff, stock)[0, 1] / np.var(stock, ddof = 1)
    corrected = payoff - beta * (stock - S)
    
    std_error = np.std(corrected, ddof = 1) / math.sqrt(n_paths)
    return np.mean(corrected), std_error

def percentage_reduction_with_control(S, K, T, r, sigma, n_paths, kind = "call", seed = None):
    _, se_plain = mc_price(S, K, T, r, sigma, n_paths, kind, seed)
    _, se_control = mc_price_control(S, K, T, r, sigma, n_paths, kind, seed)
    print((1 - se_control / se_plain) * 100, "% reduction")
        
    