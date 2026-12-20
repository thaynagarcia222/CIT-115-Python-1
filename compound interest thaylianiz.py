# Name: Thaylianiz Garcia
# Assignment: Compound Interest
# What I liked: learning how to use python to calculate compound interest and see how an investment grows overtime
# What I struggled with: my biggest struggle was understanding how to use the formulas correctly
# Why parentheses are needed: parentheses are necessary to make sure python calculates the parts of the formula correctly before multiplying and raising the result to a power

# Three things I learned:
# 1. how to get user input and convert it using float and int
# 2. i learned how to convert an interest rate from a percentage into a decimal by dividing it by 100
# 3. i learned how to use exponents and formatted strings to calculate and display the future value of an investment

fPrincipalTG = float(input("Enter the starting principal: ")) # investment details
fRateTG = float(input("Enter the annual interest rate: "))
iCompoundingTG = int(input("How many times per year is the interest compounded? "))
fYearsTG = float(input("For how many years will the account earn interest? "))

fRateTG = fRateTG / 100 # change to decimal
fFutureValueTG = fPrincipalTG * (1 + fRateTG / iCompoundingTG) ** (iCompoundingTG *
fYearsTG) # find future value

# formatted results
print(f"At the end of {fYearsTG:g} years you will have $ {fFutureValueTG:,.2f}")
