# Sharpe Ratio Calculator (Risk vs Return)
print("Sharpe Ratio Calculator")

Rp  = float(input ( " enter Portfolio Return (Rp)"))
Rf  = float(input ( "  enter Risk-Free Rate (Rf)"))
sigma  = float(input ( " Portfolio Volatility (sigma)"))

# mathematical formula: sharp ratio = Rp - Rf / sigma
sharpe_ratio = (Rp - Rf) / sigma

print(f"Sharpe Ratio: {sharpe_ratio:.2f})