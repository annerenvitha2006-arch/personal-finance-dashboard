import pandas as pd

df = pd.read_csv("../data/Personal_Finance_dataset.csv")

print("First 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nInfo:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nUnique Categories:")
print(df["Category"].unique())

print("\nUnique Types:")
print(df["Type"].unique())