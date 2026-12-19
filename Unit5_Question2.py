# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 5
# Question : 5.2
"""Multi-Chart Student Performance Report (Pandas + Matplotlib)."""
import os

import matplotlib
matplotlib.use("Agg")                       # save files without opening a window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- 1. Build the dataset (24 students, 5 subjects) ----------
rng = np.random.default_rng(42)
marks = rng.integers(30, 100, size=(24, 5))
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student {i:02d}" for i in range(1, 25)])

# ---------- 2. Computations ----------
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    if p >= 80:
        return "A"
    if p >= 70:
        return "B"
    if p >= 60:
        return "C"
    if p >= 50:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", averages)
print("\nGrade distribution:\n", grade_counts.astype(int))
df.round(2).to_csv(os.path.join(BASE, "students_data.csv"), index=False)

# ---------- 3a. Bar chart ----------
colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black",
              label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.axhline(averages.mean(), color="gray", linestyle="--",
           label=f"Overall mean ({averages.mean():.1f})")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle=":", alpha=0.7)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_subject_averages.png"), dpi=300)
plt.close(fig)

# ---------- 3b. Pie chart ----------
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.0] * len(grade_counts)
explode[int(np.argmax(grade_counts.values))] = 0.12       # explode the top slice
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
    explode=explode, startangle=90, shadow=True,
    colors=["#4caf50", "#8bc34a", "#ffc107", "#ff9800", "#f44336"][:len(grade_counts)])
ax.legend(wedges, [f"Grade {g} ({int(c)})" for g, c in grade_counts.items()],
          title="Grades", loc="center left", bbox_to_anchor=(1, 0.5))
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300)
plt.close(fig)

# ---------- 3c. Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#17becf", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean ({df['Percentage'].mean():.1f}%)")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle=":", alpha=0.7)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "hist_percentages.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentages.png")
