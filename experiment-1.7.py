
principal = float(input("Enter Principal amount: "))
rate = float(input("Enter Rate of interest: "))
time = float(input("Enter Time period (in years): "))

simple_interest = (principal * rate * time) / 100

print(f"Simple Interest is: {simple_interest}")
print(f"Total Amount to pay back: {principal + simple_interest}")
