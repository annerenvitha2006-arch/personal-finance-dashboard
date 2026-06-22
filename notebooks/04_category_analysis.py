import pandas as pd

df = pd.read_csv("../data/Personal_Finance_dataset.csv")

# Only expenses
expenses = df[df["Type"] == "Expense"]

category_spending = (
    expenses.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("Category Wise Spending")
print("----------------------")
print(category_spending)