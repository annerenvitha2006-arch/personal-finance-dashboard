import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("../data/Personal_Finance_dataset.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Create Year-Month column
df["YearMonth"] = df["Date"].dt.to_period("M")

# Monthly Income
income = (
    df[df["Type"] == "Income"]
    .groupby("YearMonth")["Amount"]
    .sum()
)

# Monthly Expense
expense = (
    df[df["Type"] == "Expense"]
    .groupby("YearMonth")["Amount"]
    .sum()
)

# Plot
plt.figure(figsize=(12,6))

income.plot(label="Income")
expense.plot(label="Expense")

plt.title("Monthly Income vs Expense")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()

plt.tight_layout()

# Save image
plt.savefig("../screenshots/monthly_income_expense_trend.png")

plt.show()