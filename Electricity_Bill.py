usage = float(input("Enter your electricity usage in kWh: "))

total_cost = 0

if usage <= 100:
    total_cost = usage * 0.10
elif usage <= 300:
    total_cost = usage * 0.15
else:
    total_cost = usage * 0.20

print("\n----- Electricity Bill -----")
print(f"Usage: {usage} kWh")
print(f"Total Cost: ${total_cost:.2f}")