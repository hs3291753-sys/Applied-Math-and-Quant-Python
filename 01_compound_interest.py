# compound interest model
print( "compound intrest calculator")

p = float(input("enter the pricipal ammoount (p)in usd:"))
r = float(input("enter annual interest rate (r) in percentage such as 10 for 10%:"))
t = float(input("  enter time horizon (t) in years such as 2 for 2 years:"))

#mathematical formula for compund interest A = p * ( 1 + r/100) ** t
A = p * (1 +  r / 100) **  t 
total_interest = A - p 

print(f"final portfolio value (A): {A}")
print(f"total compound interest earned (I): {total_interest}")
