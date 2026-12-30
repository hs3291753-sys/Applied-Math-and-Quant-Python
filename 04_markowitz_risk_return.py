# markowitz risk return calculator
import matplotlib . pyplot as plt

# data for x axis risk_volatility and y axis expected_return

risk_volatility = [5, 8, 12, 16, 20]
expected_return = [6, 9, 12, 14, 15]

# plootting the ggraph wiith color = green and marker = o
plt.plot(risk_volatility, expected_return, color="green", marker="o", linestyle="-", label="Frontier")
# graph plotiing and stylinng 
plt. xlabel("risk_volatility in %")
plt.ylabel("expected_return  in  %")
plt.title ("Markowitz Risk-Return Trade-off (Portfolio Frontier)")
plt.legend()
plt.grid(True)
plt.show()