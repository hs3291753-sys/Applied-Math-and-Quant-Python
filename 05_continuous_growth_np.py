
# Continuous Compounding Growth
import numpy as  np
import matplotlib.pyplot as plt

# step 1: set parametre
P  = 1000.0  #---Initial Principal ($)
mu = 0.12    #---Annual Drift / Return Rate (12%)
T  = 10.0    #---Total Time (years)

#step 2: time array
t = np.linspace(0, T, 100)

#step 3: mathematical formula
v = P * np.exp(mu * t)

#step 4: graph visualization 
plt.figure(figsize=(8, 5))
plt.plot(t, v, color='purple', linewidth=2, label='Continuous Growth (12%)')

#step 5: styling
plt.title("Continuous Compounding Trajectory", fontsize=14, fontweight='bold')
plt.xlabel("Time (Years)")
plt.ylabel("Portfolio Value ($)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()

