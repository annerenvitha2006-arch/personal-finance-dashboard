import pandas as pd

# Load data
df = pd.read_csv("../data/Personal_Finance_dataset.csv")

# Income
total_income = df[df["Type"] == "Income"]["Amount"].sum()

# Expenses
total_expense = df[df["Type"] == "Expense"]["Amount"].sum()

# Savings
net_savings = total_income - total_expense

# Savings Rate
savings_rate = (net_savings / total_income) * 100

print("Financial Summary")
print("-----------------")
print(f"Total Income: ₹{total_income:,.2f}")
print(f"Total Expenses: ₹{total_expense:,.2f}")
print(f"Net Savings: ₹{net_savings:,.2f}")
print(f"Savings Rate: {savings_rate:.2f}%")