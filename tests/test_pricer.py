import math
import pytest
from pricer.black_scholes import price

S, K, T, r, sigma = 100, 105, 1, 0.05, 0.2

def test_call_value():
    assert price(S, K, T, r, sigma, "call") == pytest.approx(8.0214, abs = 1e-4)
    
def test_put_value():
    assert price(S, K, T, r, sigma, "put") == pytest.approx(7.9004, abs = 1e-4)
    
def test_put_call_parity():
    call = price(S, K, T, r, sigma, "call")
    put = price(S, K, T, r, sigma, "put")
    assert call - put == pytest.approx(S - K * math.exp(-r * T))