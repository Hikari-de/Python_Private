import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")
summary = df.groupby("class")["dstt"].mean()
data = df.dropna(subset=["giải tích", "dstt"])

weeks = [1, 2, 3, 4, 5]
an = [3, 5, 4, 6, 8]
binh = [2, 3, 5, 5, 6]
colors = {"AI01": "#4C72B0", "AI02": "#DD8452", "AI03": "#55A868"}

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].bar(summary.index, summary.values, color=[colors[c] for c in summary.index])
axes[0, 0].set_ylim(0, 10)
axes[0, 0].set_title("Average DSTT score by class")
axes[0, 0].set_xlabel("Class")
axes[0, 0].set_ylabel("Average score")

axes[0, 1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], color="#4C72B0", edgecolor="white")
axes[0, 1].set_title("Distribution of DSTT scores")
axes[0, 1].set_xlabel("Score")
axes[0, 1].set_ylabel("Number of students")

axes[1, 0].plot(weeks, an, color="#4C72B0", marker="o", label="An")
axes[1, 0].plot(weeks, binh, color="#DD8452", marker="s", label="Binh")
axes[1, 0].set_xticks(weeks)
axes[1, 0].set_title("Self-study hours per week")
axes[1, 0].set_xlabel("Week")
axes[1, 0].set_ylabel("Hours")
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.4)

for cls, group in data.groupby("class"):
    axes[1, 1].scatter(group["giải tích"], group["dstt"], color=colors[cls], label=cls, s=50)
axes[1, 1].set_xlim(0, 10)
axes[1, 1].set_ylim(0, 10)
axes[1, 1].set_title("Giải tích vs DSTT scores by class")
axes[1, 1].set_xlabel("Giải tích")
axes[1, 1].set_ylabel("DSTT")
axes[1, 1].legend(title="Class")
axes[1, 1].grid(True, alpha=0.3)

fig.tight_layout(pad=2.5)
fig.savefig("tong_quan_diem.png", dpi=150)
plt.show()
