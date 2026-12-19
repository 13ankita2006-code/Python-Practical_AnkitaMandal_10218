
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean
from html import escape

# 1. Create sample CSV file
records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [101, "Ananya", "CSE", 85, "Pass"],
    [102, "Rahul", "ECE", 67, "Pass"],
    [103, "Priya", "CSE", 92, "Pass"],
    [104, "Amit", "IT", 55, "Fail"],
    [105, "Sneha", "ECE", 78, "Pass"],
    [106, "Rohan", "IT", 88, "Pass"],
    [107, "Kavya", "CSE", 73, "Pass"],
    [108, "Arjun", "ECE", 45, "Fail"],
    [109, "Neha", "IT", 95, "Pass"],
    [110, "Vikash", "CSE", 62, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

print("CSV file created successfully!")

# 2. Read CSV file
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        students.append(row)

# 3. Calculate summary statistics per branch
group_data = defaultdict(list)

for student in students:
    group_data[student["Branch"]].append(student["Score"])

print("\n===== SUMMARY STATISTICS =====")

summary = {}

for branch, scores in group_data.items():
    summary[branch] = {
        "Count": len(scores),
        "Mean": round(mean(scores), 2),
        "Minimum": min(scores),
        "Maximum": max(scores)
    }

    print(f"\nBranch: {branch}")
    print(f"Count   : {summary[branch]['Count']}")
    print(f"Mean    : {summary[branch]['Mean']}")
    print(f"Minimum : {summary[branch]['Minimum']}")
    print(f"Maximum : {summary[branch]['Maximum']}")

# 4. Filter records with score >= 70
threshold = 70

filtered_students = [
    student for student in students
    if student["Score"] >= threshold
]

print(f"\nStudents scoring at least {threshold}:")
for student in filtered_students:
    print(student["Name"], student["Score"])

# 5. Export cleaned data to JSON
json_data = {
    "threshold": threshold,
    "summary": summary,
    "students": filtered_students
}

with open("cleaned_students.json", "w") as file:
    json.dump(json_data, file, indent=4)

print("\nJSON file exported successfully!")

# 6. Export cleaned data to XML
root = ET.Element("StudentRecords")

summary_element = ET.SubElement(root, "Summary")

for branch, details in summary.items():
    branch_element = ET.SubElement(summary_element, "Branch")
    branch_element.set("name", branch)

    for key, value in details.items():
        child = ET.SubElement(branch_element, key)
        child.text = str(value)

students_element = ET.SubElement(root, "FilteredStudents")

for student in filtered_students:
    student_element = ET.SubElement(students_element, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write(
    "cleaned_students.xml",
    encoding="utf-8",
    xml_declaration=True
)

print("XML file exported successfully!")

# 7. Generate styled HTML report
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Student ETL Report</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f4f4f4;
            padding: 20px;
        }
        h1, h2 {
            color: #2c3e50;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            background: white;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: center;
        }
        th {
            background-color: #3498db;
            color: white;
        }
        tr:nth-child(even) {
            background-color: #eeeeee;
        }
    </style>
</head>
<body>
    <h1>Student ETL Pipeline Report</h1>
    <h2>Summary Statistics</h2>
    <table>
        <tr>
            <th>Branch</th>
            <th>Count</th>
            <th>Mean</th>
            <th>Minimum</th>
            <th>Maximum</th>
        </tr>
"""

for branch, details in summary.items():
    html_content += f"""
        <tr>
            <td>{escape(branch)}</td>
            <td>{details['Count']}</td>
            <td>{details['Mean']}</td>
            <td>{details['Minimum']}</td>
            <td>{details['Maximum']}</td>
        </tr>
"""

html_content += """
    </table>

    <h2>Filtered Student Records (Score >= 70)</h2>
    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Branch</th>
            <th>Score</th>
            <th>Status</th>
        </tr>
"""

for student in filtered_students:
    html_content += f"""
        <tr>
            <td>{student['ID']}</td>
            <td>{escape(student['Name'])}</td>
            <td>{escape(student['Branch'])}</td>
            <td>{student['Score']}</td>
            <td>{escape(student['Status'])}</td>
        </tr>
"""

html_content += """
    </table>
</body>
</html>
"""

with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("HTML report generated successfully!")
print("\nETL Pipeline completed successfully!")
