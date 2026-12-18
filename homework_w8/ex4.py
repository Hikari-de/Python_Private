import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")

summary = df.groupby("class")["dstt"].agg(count="count", mean="mean")
print(summary)
print("Comment: class", summary["mean"].idxmax(), "has the highest average DSTT score:", summary["mean"].max())

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

axes[0].bar(summary.index, summary["mean"], color=["#4C72B0", "#DD8452", "#55A868"])
axes[0].set_ylim(0, 10)
axes[0].set_title("Average DSTT score by class")
axes[0].set_xlabel("Class")
axes[0].set_ylabel("Average score")

axes[1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], color="#4C72B0", edgecolor="white")
axes[1].set_title("Distribution of DSTT scores")
axes[1].set_xlabel("Score")
axes[1].set_ylabel("Number of students")

fig.tight_layout()
fig.savefig("bao_cao_diem.png", dpi=150)
plt.show()
