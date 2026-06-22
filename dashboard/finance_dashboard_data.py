import pandas as pd

df = pd.read_csv("../data/Personal_Finance_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()
df["YearMonth"] = df["Date"].dt.to_period("M")

income = df[df["Type"] == "Income"]
expense = df[df["Type"] == "Expense"]

print("TOTAL INCOME:", income["Amount"].sum())
print("TOTAL EXPENSE:", expense["Amount"].sum())
print("NET SAVINGS:", income["Amount"].sum() - expense["Amount"].sum())

category_summary = expense.groupby("Category")["Amount"].sum().reset_index()
monthly_summary = df.groupby(["YearMonth", "Type"])["Amount"].sum().unstack(fill_value=0)

df.to_csv("../dashboard/cleaned_transactions.csv", index=False)
category_summary.to_csv("../dashboard/category_summary.csv", index=False)
monthly_summary.to_csv("../dashboard/monthly_summary.csv", index=False)

print("Dashboard dataset created successfully!")