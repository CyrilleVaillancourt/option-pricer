import numpy as np
import matplotlib.pyplot as plt
from pricer.monte_carlo import mc_price, mc_price_antithetic, mc_price_control

S, K, T, r, sigma = 100, 105, 1, 0.05, 0.2
paths = [1000, 10000, 100000, 1000000]
methods = {
    "Plain": mc_price,
    "Antithetic": mc_price_antithetic,
    "Control variate": mc_price_control
    }

for name, f in methods.items():
    errors = []
    for n in paths:
        _, std_error = f(S, K, T, r, sigma,n, "call", seed=42)
        errors.append(std_error)
    
    slope = np.polyfit(np.log(paths), np.log(errors), 1)[0]
    print(name, "slope:", slope)
    plt.loglog(paths, errors, marker = "o", label = name)

plt.xlabel("Number of paths")
plt.ylabel("Standard error")
plt.title("Monte Carlo convergence")
plt.legend()
plt.savefig("convergence.png", dpi=150)
plt.show()
    
for name, f in methods.items():
    print(name, f(S, K, T, r, sigma, 100_000, "call", seed=42))
    
                       