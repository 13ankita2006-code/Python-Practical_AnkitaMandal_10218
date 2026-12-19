
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Create DataFrame of 25 students across 5 subjects
data = {
    "Student": [
        "Ananya", "Rahul", "Priya", "Amit", "Sneha",
        "Rohan", "Kavya", "Arjun", "Neha", "Vikash",
        "Ishita", "Karan", "Meera", "Aditya", "Pooja",
        "Riya", "Manish", "Simran", "Aryan", "Nisha",
        "Sahil", "Tanya", "Deepak", "Swati", "Varun"
    ],
    "Python": [
        92, 78, 88, 65, 95, 72, 84, 58, 91, 76,
        82, 69, 97, 74, 86, 93, 61, 89, 79, 90,
        67, 85, 73, 96, 80
    ],
    "Java": [
        85, 82, 91, 70, 88, 68, 79, 55, 94, 73,
        87, 64, 90, 78, 81, 96, 59, 83, 75, 89,
        71, 92, 66, 95, 84
    ],
    "Maths": [
        90, 75, 86, 60, 92, 70, 88, 50, 89, 80,
        84, 65, 98, 72, 85, 91, 62, 87, 77, 93,
        69, 82, 74, 96, 79
    ],
    "English": [
        88, 80, 92, 72, 85, 76, 90, 60, 87, 78,
        83, 70, 94, 75, 89, 95, 65, 86, 81, 91,
        73, 84, 77, 93, 82
    ],
    "AI_ML": [
        95, 84, 90, 68, 93, 74, 86, 52, 92, 79,
        89, 67, 96, 80, 87, 94, 63, 91, 78, 85,
        71, 88, 76, 97, 83
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "English", "AI_ML"]

# 2. Calculate total marks and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# 3. Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# 4. Calculate subject averages
subject_averages = df[subjects].mean()

print("===== STUDENT PERFORMANCE REPORT =====")
print(df)

print("\n===== SUBJECT AVERAGES =====")
print(subject_averages)

print("\n===== GRADE DISTRIBUTION =====")
print(df["Grade"].value_counts())

print("\n===== OVERALL STATISTICS =====")
print(df["Percentage"].describe())

# 5. Bar Chart - Subject Average Marks
plt.figure(figsize=(10, 6))

colors = ["skyblue", "orange", "green", "purple", "tomato"]

bars = plt.bar(
    subjects,
    subject_averages,
    color=colors,
    label="Average Marks"
)

# Display value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.2f}",
        ha="center",
        va="bottom"
    )

plt.title("Average Marks per Subject", fontsize=16)
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 105)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("subject_average_bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# 6. Pie Chart - Grade Distribution
grade_counts = df["Grade"].value_counts().sort_index()

explode = [0.1 if count == grade_counts.max() else 0
           for count in grade_counts.values]

plt.figure(figsize=(8, 8))

plt.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(
    grade_counts.index,
    title="Grades",
    loc="best"
)

plt.savefig("grade_distribution_pie_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# 7. Histogram - Overall Percentage Distribution
plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("percentage_distribution_histogram.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nAll three charts saved successfully!")
