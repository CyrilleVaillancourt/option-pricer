import math
import pytest
from pricer.black_scholes import price, delta, gamma, vega
from pricer.monte_carlo import mc_price, mc_price_antithetic, mc_price_control
from pricer.implied_vol import implied_vol

S, K, T, r, sigma = 100, 105, 1, 0.05, 0.2

# Tests for Black-Scholes:

def test_call_value():
    assert price(S, K, T, r, sigma, "call") == pytest.approx(8.0214, abs = 1e-4)
    
def test_put_value():
    assert price(S, K, T, r, sigma, "put") == pytest.approx(7.9004, abs = 1e-4)
    
def test_put_call_parity():
    call = price(S, K, T, r, sigma, "call")
    put = price(S, K, T, r, sigma, "put")
    assert call - put == pytest.approx(S - K * math.exp(-r * T))

# Tests for Greeks:

def test_call_delta():
    h = 0.01
    up = price(S + h, K, T, r, sigma, "call")
    down = price(S - h, K, T, r, sigma, "call")
    estimate = (up - down)/ (2 * h)
    assert delta(S, K, T, r, sigma, "call") == pytest.approx(estimate, abs = 1e-6)

def test_put_delta():
    h = 0.01
    up = price(S + h, K, T, r, sigma, "put")
    down = price(S - h, K, T, r, sigma, "put")
    estimate = (up - down)/ (2 * h)
    assert delta(S, K, T, r, sigma, "put") == pytest.approx(estimate, abs = 1e-6)
    
def test_gamma():
    h = 0.01
    up = delta(S + h, K, T, r, sigma, "call")
    down = delta(S - h, K, T, r, sigma, "call")
    estimate = (up - down)/ (2 * h)
    assert gamma(S, K, T, r, sigma) == pytest.approx(estimate, abs = 1e-6)
    
def test_vega():
    h = 0.01
    up = price(S, K, T, r, sigma + h, "put")
    down = price(S, K, T, r, sigma - h, "put")
    estimate = (up - down)/ (2 * h)
    assert vega(S, K, T, r, sigma) == pytest.approx(estimate, abs = 1e-3)

# Tests for Monte Carlo
def test_mc_call():
    estimate, std_error = mc_price(S, K, T, r, sigma, 100000, "call", seed=42)
    exact = price(S, K, T, r, sigma, "call")
    assert estimate == pytest.approx(exact, abs = 3 * std_error)
    
def test_mc_put():
    estimate, std_error = mc_price(S, K, T, r, sigma, 100000, "put", seed=42)
    exact = price(S, K, T, r, sigma, "put")
    assert estimate == pytest.approx(exact, abs = 3 * std_error)
    
# Tests for Monte Carlo Antithetic

def test_mc_antithetic_call():
    estimate, std_error = mc_price_antithetic(S, K, T, r, sigma, 100000, "call", seed=42)
    exact = price(S, K, T, r, sigma, "call")
    assert estimate == pytest.approx(exact, abs=3 * std_error)

def test_mc_antithetic_put():
    estimate, std_error = mc_price_antithetic(S, K, T, r, sigma, 100000, "put", seed=42)
    exact = price(S, K, T, r, sigma, "put")
    assert estimate == pytest.approx(exact, abs=3 * std_error)

# Tests for Monte Carlo Control

def test_mc_control_call():
    estimate, std_error = mc_price_control(S, K, T, r, sigma, 100000, "call", seed=42)
    exact = price(S, K, T, r, sigma, "call")
    assert estimate == pytest.approx(exact, abs=3 * std_error)
    
def test_mc_control_put():
    estimate, std_error = mc_price_control(S, K, T, r, sigma, 100000, "put", seed=42)
    exact = price(S, K, T, r, sigma, "put")
    assert estimate == pytest.approx(exact, abs=3 * std_error)
    
def test_variance_reduction():
    _, se_plain = mc_price(S, K, T, r, sigma, 100000, "call", seed=42)
    _, se_anti = mc_price_antithetic(S, K, T, r, sigma, 100000, "call", seed=42)
    _, se_control = mc_price_control(S, K, T, r, sigma, 100000, "call", seed=42)
    assert se_control < se_anti < se_plain
    
# Tests for Implied Volatility

def test_implied_vol_call():
    market_price = price(S, K, T, r, 0.2, "call")
    assert implied_vol(market_price, S, K, T, r, "call") == pytest.approx(0.2, abs=1e-6)

def test_implied_vol_put():
    market_price = price(S, K, T, r, 0.2, "put")
    assert implied_vol(market_price, S, K, T, r, "put") == pytest.approx(0.2, abs=1e-6)

def test_impossible_price():
    with pytest.raises(ValueError):
        implied_vol(101, S, K, T, r, "call")
        