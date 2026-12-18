import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")
subjects = ["giải tích", "triết", "dstt"]

df["average"] = df[subjects].mean(axis=1, skipna=False)

complete = df[df["average"].notna()]
top3 = complete.sort_values("average", ascending=False).head(3)

print("Top 3 students:")
print(top3[["name", "class", "average"]].round(2).to_string(index=False))
print("Students with full scores:", len(complete))
print("Students without average:", df["average"].isna().sum())
