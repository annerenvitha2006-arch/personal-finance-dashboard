import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("../data/Personal_Finance_dataset.csv")

# Filter expenses only
expenses = df[df["Type"] == "Expense"]

# Category-wise spending
category_spending = (
    expenses.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

# Create chart
plt.figure(figsize=(10, 6))
category_spending.plot(kind="bar")

plt.title("Category Wise Spending")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.tight_layout()

# Save image
plt.savefig("../screenshots/category_spending.png")

# Close plot
plt.close()

print("Chart created and saved!")