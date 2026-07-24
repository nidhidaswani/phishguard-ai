import pandas as pd

df = pd.read_csv("training/data/Phishing_Email.csv")

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isna().sum())

print("\nLabel counts:")
print(df["label"].value_counts())

print("\nDuplicate emails:")
print(df["text_combined"].duplicated().sum())