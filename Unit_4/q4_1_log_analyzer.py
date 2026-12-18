# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 4
# Question Number: 4.1

# Multi-File Log Analyzer & Report Generator
import os
import random
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

# ---- generate sample log (write mode) ----
random.seed(7)
levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User login successful", "Server started on port 8080", "Backup completed successfully", "Request processed in 120ms"],
    "WARNING": ["High memory usage detected", "Disk space running low", "Slow database response"],
    "ERROR": ["Database connection failed", "Request timeout occurred", "Null pointer exception in module"],
}
with open(LOG, "w") as f:
    for i in range(24):
        lvl = random.choice(levels)
        f.write(f"2026-12-18 10:{i:02d}:{random.randint(0, 59):02d} | {lvl} | {random.choice(messages[lvl])}\n")

# ---- analyse (read mode) ----
lines = words = chars = 0
sev = Counter()
word_counter = Counter()
with open(LOG, "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        words += len(line.split())
        parts = line.rstrip("\n").split(" | ", 2)
        sev[parts[1]] += 1
        for w in parts[2].split():
            word_counter[w.lower().strip(".,")] += 1
top5 = word_counter.most_common(5)

# ---- write report (write mode) ----
with open(REPORT, "w") as r:
    r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {sev[lvl]}\n")
    r.write("\nTop 5 most frequent words (messages):\n")
    for i, (w, c) in enumerate(top5, 1):
        r.write(f"  {i}. {w:<12} {c}\n")

# ---- append audit (append mode) ----
with open(AUDIT, "a") as a:
    a.write(f"Log analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open(REPORT) as r:
    print(r.read())
print("Files generated: server.log, report.txt, audit.txt")
