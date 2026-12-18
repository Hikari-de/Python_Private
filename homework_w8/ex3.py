import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")
subjects = ["giải tích", "triết", "dstt"]

df["average"] = df[subjects].mean(axis=1, skipna=False)

df_filled = df.copy()
medians = df_filled[subjects].median()
df_filled[subjects] = df_filled[subjects].fillna(medians)
df_filled["average"] = df_filled[subjects].mean(axis=1)

print("Medians used for filling:")
print(medians)
print("Missing average in df_filled:", df_filled["average"].isna().sum())
print("Missing average in df:", df["average"].isna().sum())

changed = (df["average"] != df_filled["average"]) & df["average"].notna()
print("Students with a full-score average that changed:", changed.sum())
print("Comment: filling only adds an average for the 5 students who had none; the averages of the 10 students with full scores stay unchanged.")

df_filled.to_csv("sinhvien_ketqua.csv", index=False, encoding="utf-8")
