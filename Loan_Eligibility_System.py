salary = float(input("Enter your monthly salary: "))
credit_score = int(input("Enter your credit score: "))
years = int(input("Enter your employment duration (years): "))

conditions_met = 0

if salary >= 3000:
    conditions_met += 1

if credit_score >= 650:
    conditions_met += 1

if years >= 2:
    conditions_met += 1

if conditions_met == 3:
    result = "Loan Approved"
elif conditions_met == 2:
    result = "Conditionally Approved"
else:
    result = "Loan Rejected"

print("\n--- Loan Eligibility Result ---")
print("Conditions met:", conditions_met)
print("Final Decision:", result)