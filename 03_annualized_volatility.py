# annualize volatility calculator 
print("annualized volatility calculator")
sigma_daily = float(input("Daily Volatility (sigma_daily)in %:"))
n = float(input("Trading Days (N), such 252"))

# mathematical formula: sigma_annualy = sigma_daily * n **0.5
sigma_annualy = sigma_daily*(n**0.5)
print(f"annualized volatility: {sigma_annualy:.2f}%")