# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 4
# Question : 4.2
"""Structured Data ETL Pipeline: CSV -> JSON, XML and HTML."""
import csv
import json
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60          # keep students scoring at least this much

# ---------- 1. Create the CSV ----------
rows = [
    ("S01", "Aarav Mehta", "CSE", 82, "Pass"),
    ("S02", "Diya Patel", "ECE", 74, "Pass"),
    ("S03", "Rohan Gupta", "CSE", 45, "Fail"),
    ("S04", "Isha Nair", "MECH", 68, "Pass"),
    ("S05", "Kabir Singh", "ECE", 91, "Pass"),
    ("S06", "Meera Joshi", "CIVIL", 56, "Fail"),
    ("S07", "Vihaan Rao", "MECH", 63, "Pass"),
    ("S08", "Anaya Das", "CSE", 88, "Pass"),
    ("S09", "Arjun Kapoor", "CIVIL", 72, "Pass"),
    ("S10", "Sara Khan", "ECE", 39, "Fail"),
    ("S11", "Dev Malhotra", "CSE", 77, "Pass"),
    ("S12", "Tara Reddy", "MECH", 59, "Fail"),
]
with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(rows)

# ---------- 2. Read the CSV ----------
with open(CSV_FILE, newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["Score"] = int(r["Score"])               # type casting

# ---------- 3. Statistics ----------
scores = [r["Score"] for r in records]
overall = {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
           "min": min(scores), "max": max(scores)}

groups = {}
for r in records:
    groups.setdefault(r["Branch"], []).append(r["Score"])
by_branch = {
    branch: {"count": len(v), "mean": round(sum(v) / len(v), 2), "min": min(v), "max": max(v)}
    for branch, v in sorted(groups.items())
}

# ---------- 4. Filter ----------
cleaned = [r for r in records if r["Score"] >= THRESHOLD]

summary = {"threshold": THRESHOLD, "overall": overall, "by_branch": by_branch}

# ---------- 5a. JSON ----------
with open(os.path.join(BASE, "students_clean.json"), "w") as f:
    json.dump({"summary": summary, "records": cleaned}, f, indent=4)

# ---------- 5b. XML ----------
root = ET.Element("report", threshold=str(THRESHOLD))
stats = ET.SubElement(root, "summary")
ET.SubElement(stats, "overall", {k: str(v) for k, v in overall.items()})
for branch, s in by_branch.items():
    ET.SubElement(stats, "branch", name=branch, **{k: str(v) for k, v in s.items()})
students = ET.SubElement(root, "students")
for r in cleaned:
    st = ET.SubElement(students, "student", id=r["ID"])
    for field in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, field.lower()).text = str(r[field])
tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write(os.path.join(BASE, "students_clean.xml"), encoding="utf-8", xml_declaration=True)

# ---------- 5c. HTML ----------
def html_table(headers, data):
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in data)
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"

branch_rows = [(b, s["count"], s["mean"], s["min"], s["max"]) for b, s in by_branch.items()]
student_rows = [(r["ID"], r["Name"], r["Branch"], r["Score"], r["Status"]) for r in cleaned]
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Student Score Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 2rem; color: #222; }}
  h1 {{ color: #1f4e79; }}
  table {{ border-collapse: collapse; margin-bottom: 2rem; min-width: 480px; }}
  th {{ background: #1f4e79; color: #fff; padding: 8px 14px; text-align: left; }}
  td {{ padding: 8px 14px; border-bottom: 1px solid #ddd; }}
  tr:nth-child(even) {{ background: #f2f6fa; }}
</style>
</head>
<body>
<h1>Student Score Report</h1>
<p>Overall: {overall['count']} students, mean {overall['mean']}, min {overall['min']}, max {overall['max']}.
Showing students with score &ge; {THRESHOLD} ({len(cleaned)} of {len(records)}).</p>
<h2>Branch Summary</h2>
{html_table(["Branch", "Count", "Mean", "Min", "Max"], branch_rows)}
<h2>Filtered Students</h2>
{html_table(["ID", "Name", "Branch", "Score", "Status"], student_rows)}
</body>
</html>
"""
with open(os.path.join(BASE, "students_report.html"), "w", encoding="utf-8") as f:
    f.write(page)

print("Overall:", overall)
for b, s in by_branch.items():
    print(f"  {b:<6}", s)
print(f"{len(cleaned)} of {len(records)} records kept (score >= {THRESHOLD}).")
print("Created: students.csv, students_clean.json, students_clean.xml, students_report.html")
