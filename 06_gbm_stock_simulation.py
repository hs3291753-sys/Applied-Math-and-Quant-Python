import numpy as np 
import matplotlib .pyplot as plt 

# step1: ste parameter 
S0 = 100.0     #---Initial Stock Price
mu = 0.15      #---Expected Annual Return  (15%)
sigma = 0.25   #---Annual Volatility / Risk (25%)
T = 1.0        #---Total Time 
N = 252        #---trading days
dt = T/N    #---Time Step

# step2 : generate random market shocks
np.random.seed(42) #---set seed for Reproducibility
dW = np.random.normal(0, np.sqrt(dt), N)  #---make 252 normal random steps

# step 3 : stock price calculate 
t = np.linspace(0, T, N)  
W = np.cumsum(dW)
S = S0 * np.exp((mu - 0.5 * sigma**2) * t + sigma * W)

# step 4 : graph visualization 

plt.plot(t,S, color='darkblue', linewidth=1.5, label='Simulated Stock Path')

# step 5 : stylling 
plt.title("Geometric Brownian Motion (GBM) Stock Simulation")
plt.xlabel( "Time (Years)")
plt.ylabel("Stock Price ($)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()