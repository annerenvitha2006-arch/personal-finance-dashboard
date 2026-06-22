import pandas as pd

# Load data
df = pd.read_csv("../data/Personal_Finance_dataset.csv")

# Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create Year column
df["Year"] = df["Date"].dt.year

# Create Month column
df["Month"] = df["Date"].dt.month_name()

# Create Month Number column
df["Month_Number"] = df["Date"].dt.month

# Check results
print(df.head())

print("\nData Types:")
print(df.dtypes)