# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 4
# Question : 4.1
"""Multi-File Log Analyzer & Report Generator."""
import os
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

LEVELS = ["INFO", "WARNING", "ERROR"]

# ---------- 1. Generate server.log (mode 'w') ----------
entries = [
    ("INFO", "Server started on port 8080"),
    ("INFO", "User login successful for admin"),
    ("WARNING", "High memory usage detected on node-1"),
    ("INFO", "Database connection established"),
    ("ERROR", "Database query timeout on orders table"),
    ("INFO", "User login successful for guest"),
    ("WARNING", "Disk usage above 80 percent"),
    ("ERROR", "Failed to send email notification"),
    ("INFO", "Cache cleared successfully"),
    ("INFO", "User logout completed for admin"),
    ("WARNING", "Slow response from payment gateway"),
    ("ERROR", "Database connection lost"),
    ("INFO", "Database connection established"),
    ("INFO", "Scheduled backup started"),
    ("INFO", "Scheduled backup completed"),
    ("WARNING", "High memory usage detected on node-2"),
    ("ERROR", "Payment gateway request failed"),
    ("INFO", "User login successful for admin"),
    ("INFO", "Configuration reloaded successfully"),
    ("WARNING", "Disk usage above 90 percent"),
    ("INFO", "User logout completed for guest"),
    ("ERROR", "Unhandled exception in report service"),
    ("INFO", "Server health check passed"),
    ("INFO", "Server shutdown initiated"),
]
start = datetime(2026, 12, 18, 8, 0, 0)
with open(LOG, "w") as f:
    for i, (level, message) in enumerate(entries):
        stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{stamp} {level} {message}\n")

# ---------- 2. Parse the log (mode 'r') ----------
total_lines = total_words = total_chars = 0
level_counts = {level: 0 for level in LEVELS}
word_counter = Counter()

with open(LOG, "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        tokens = line.split()
        total_words += len(tokens)
        if len(tokens) > 2 and tokens[2] in level_counts:
            level_counts[tokens[2]] += 1
        for token in tokens[3:]:                   # message words only
            word = token.strip(".,;:!?-").lower()
            if word and not word.isdigit() and not word.startswith("node"):
                word_counter[word] += 1

top5 = word_counter.most_common(5)

# ---------- 3. Write report.txt (mode 'w') ----------
with open(REPORT, "w") as f:
    f.write("SERVER LOG ANALYSIS REPORT\n")
    f.write("=" * 40 + "\n")
    f.write(f"Total lines      : {total_lines}\n")
    f.write(f"Total words      : {total_words}\n")
    f.write(f"Total characters : {total_chars}\n\n")
    f.write("Severity counts\n")
    for level in LEVELS:
        f.write(f"  {level:<8}: {level_counts[level]}\n")
    f.write("\nTop 5 most frequent words\n")
    for rank, (word, count) in enumerate(top5, start=1):
        f.write(f"  {rank}. {word:<12} {count}\n")

# ---------- 4. Append to audit.txt (mode 'a') ----------
with open(AUDIT, "a") as f:
    f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Log analysis executed on {os.path.basename(LOG)}\n")

# ---------- show results ----------
with open(REPORT) as f:
    print(f.read())
print("audit.txt now contains:")
with open(AUDIT) as f:
    print(f.read())
