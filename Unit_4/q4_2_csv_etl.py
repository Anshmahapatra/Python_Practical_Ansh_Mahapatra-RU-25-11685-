# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 4
# Question Number: 4.2

# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda name: os.path.join(BASE, name)

# ---- create CSV ----
rows = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (1, "Aarav", "CSE", 82, "Pass"), (2, "Diya", "CSE", 91, "Pass"),
    (3, "Rohan", "ECE", 55, "Pass"), (4, "Isha", "ECE", 38, "Fail"),
    (5, "Kabir", "ME", 67, "Pass"), (6, "Nisha", "ME", 45, "Pass"),
    (7, "Vivek", "CSE", 29, "Fail"), (8, "Tanya", "ECE", 74, "Pass"),
    (9, "Yash", "ME", 88, "Pass"), (10, "Riya", "CSE", 63, "Pass"),
    (11, "Arjun", "ECE", 59, "Pass"), (12, "Sana", "ME", 33, "Fail"),
]
with open(P("students.csv"), "w", newline="") as f:
    csv.writer(f).writerows(rows)

# ---- read CSV ----
with open(P("students.csv"), newline="") as f:
    data = list(csv.DictReader(f))
for d in data:
    d["ID"], d["Score"] = int(d["ID"]), float(d["Score"])

# ---- statistics ----
scores = [d["Score"] for d in data]
print(f"Records: {len(data)} | Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for d in data:
    groups[d["Branch"]].append(d["Score"])
stats = {}
for br, sc in groups.items():
    stats[br] = {"count": len(sc), "mean": round(sum(sc) / len(sc), 2), "min": min(sc), "max": max(sc)}
    print(f"{br}: {stats[br]}")

# ---- filter (score >= 50) ----
cleaned = [d for d in data if d["Score"] >= 50]
print("Records after filter (Score >= 50):", len(cleaned))

# ---- JSON ----
with open(P("output.json"), "w") as f:
    json.dump({"summary": stats, "records": cleaned}, f, indent=4)

# ---- XML ----
root = ET.Element("students")
for d in cleaned:
    s = ET.SubElement(root, "student", id=str(d["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, k.lower()).text = str(d[k])
tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write(P("output.xml"), encoding="utf-8", xml_declaration=True)

# ---- HTML ----
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px} table{border-collapse:collapse;width:60%}",
        "th{background:#2c3e50;color:white;padding:8px} td{border:1px solid #ccc;padding:8px;text-align:center}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        "<h2>Student Report (Score &ge; 50)</h2><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for d in cleaned:
    html.append(f"<tr><td>{d['ID']}</td><td>{d['Name']}</td><td>{d['Branch']}</td><td>{d['Score']}</td><td>{d['Status']}</td></tr>")
html.append("</table></body></html>")
with open(P("output.html"), "w") as f:
    f.write("\n".join(html))

print("Generated: students.csv, output.json, output.xml, output.html")
