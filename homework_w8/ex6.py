import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("./sinhvien", encoding="utf-8")
data = df.dropna(subset=["giải tích", "dstt"])
print("Students plotted:", len(data))
print("Comment: the dots rise from lower left to upper right, so students with higher Giải tích scores usually also have higher DSTT scores.")

colors = {"AI01": "#4C72B0", "AI02": "#DD8452", "AI03": "#55A868"}

fig, ax = plt.subplots(figsize=(6, 5.5))
for cls, group in data.groupby("class"):
    ax.scatter(group["giải tích"], group["dstt"], color=colors[cls], label=cls, s=60)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_title("Giải tích vs DSTT scores by class")
ax.set_xlabel("Giải tích")
ax.set_ylabel("DSTT")
ax.legend(title="Class")
ax.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig("diem_hai_mon.png", dpi=150)
plt.show()
