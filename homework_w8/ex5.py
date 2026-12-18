import matplotlib.pyplot as plt

weeks = [1, 2, 3, 4, 5]
an = [3, 5, 4, 6, 8]
binh = [2, 3, 5, 5, 6]

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(weeks, an, color="#4C72B0", marker="o", label="An")
ax.plot(weeks, binh, color="#DD8452", marker="s", label="Binh")
ax.set_xticks(weeks)
ax.set_title("Self-study hours per week")
ax.set_xlabel("Week")
ax.set_ylabel("Hours")
ax.legend()
ax.grid(True, alpha=0.4)

print("Week 3: Binh studied", binh[2] - an[2], "hour more than An")
print("Week 5: An studied", an[4] - binh[4], "hours more than Binh")
print("Comment: An rose from 3 to 8 hours with one dip in week 3, while Binh rose steadily from 2 to 6 hours.")

fig.tight_layout()
fig.savefig("gio_tu_hoc.png", dpi=150)
plt.show()
