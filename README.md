# Option Pricer

Prices European options in Python using Black-Scholes and Monte Carlo.

## Features
- **Black-Scholes pricing** for European calls and puts
- **Greeks:** delta, gamma and vega, checked against finite differences
- **Monte Carlo pricing** with standard errors, vectorised with NumPy
- **Variance reduction** using antithetic variates and a control variate
- **Implied volatility** solver using bisection, which rejects impossible prices
- **Tests** with pytest, including put-call parity and comparisons of Monte Carlo with Black-Scholes

## Install (Windows)
```
git clone https://github.com/CyrilleVaillancourt/option-pricer.git
cd option-pricer
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run
```
python -m pytest
python convergence.py
```

## Results
Call with S=100, K=105, T=1, r=5%, σ=20%, using 100,000 paths:

| Method | Price | Standard error | Reduction |
|---|---|---|---|
| Black-Scholes | 8.0214 | exact | |
| Plain Monte Carlo | 8.006 | 0.042 | |
| Antithetic | 8.037 | 0.033 | 20.568% |
| Control variate | 8.046 | 0.019 | 54.531% |

![Convergence chart](convergence.png)

All three methods converge at the same rate (slope of about -1/2). 
Variance reduction lowers the error at every number of paths, but doesn't change the slope.

## Limits
- Black-Scholes assumes constant volatility and interest rates, no price jumps and no trading costs.
- It covers European options only (exercise at expiry) and ignores dividends.
- Black-Scholes assumes one constant volatility, but real option prices imply a different volatility 
  at each strike (the "volatility smile").
- The Monte Carlo pricer uses the same assumptions, so its standard error measures sampling error, 
  not model error.