# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 5
# Question Number: 5.2

# Multi-Chart Student Performance Report
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
np.random.seed(42)

subjects = ["Python", "Maths", "Physics", "English", "DBMS"]
names = ["Aarav", "Diya", "Rohan", "Isha", "Kabir", "Nisha", "Vivek", "Tanya", "Yash", "Riya",
         "Arjun", "Sana", "Dev", "Meera", "Karan", "Pooja", "Aman", "Sneha", "Rahul", "Anjali",
         "Neha", "Harsh"]
df = pd.DataFrame(np.random.randint(30, 100, size=(len(names), 5)), columns=subjects)
df.insert(0, "Name", names)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "student_data.csv"), index=False)

avg = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", avg.round(2))
print("\nGrade distribution:\n", grade_counts)

# (a) Bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg.values, color=["#3498db", "#e67e22", "#2ecc71", "#9b59b6", "#e74c3c"], label="Average Marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center", fontweight="bold")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300, bbox_inches="tight")
plt.close()

# (b) Pie chart (top slice exploded)
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts.values]
plt.figure(figsize=(7, 7))
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
        shadow=True, startangle=90, colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(grade_counts)])
plt.title("Grade Distribution (%)")
plt.legend(title="Grade", loc="upper right")
plt.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300, bbox_inches="tight")
plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#8e44ad", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.savefig(os.path.join(BASE, "histogram.png"), dpi=300, bbox_inches="tight")
plt.close()

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
