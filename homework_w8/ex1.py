import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")

print("First 5 rows:")
print(df.head())
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("Students per class:")
print(df["class"].value_counts().sort_index())
print("Missing scores:")
print(df[["giải tích", "triết", "dstt"]].isna().sum())
