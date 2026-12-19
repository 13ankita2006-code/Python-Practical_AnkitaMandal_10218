
from datetime import datetime
from collections import Counter
import re

# 1. Generate sample server log file
sample_logs = [
    "2026-12-19 08:00:01 INFO Server started successfully",
    "2026-12-19 08:01:10 INFO User login successful",
    "2026-12-19 08:02:15 WARNING High memory usage detected",
    "2026-12-19 08:03:20 ERROR Database connection failed",
    "2026-12-19 08:04:25 INFO Database connection restored",
    "2026-12-19 08:05:30 INFO User logout successful",
    "2026-12-19 08:06:35 WARNING CPU usage above threshold",
    "2026-12-19 08:07:40 ERROR Request processing failed",
    "2026-12-19 08:08:45 INFO Server health check passed",
    "2026-12-19 08:09:50 INFO Backup process started",
    "2026-12-19 08:10:55 WARNING Disk space running low",
    "2026-12-19 08:11:00 INFO Backup process completed",
    "2026-12-19 08:12:05 ERROR File access denied",
    "2026-12-19 08:13:10 INFO User login successful",
    "2026-12-19 08:14:15 WARNING Network latency detected",
    "2026-12-19 08:15:20 INFO Network connection stable",
    "2026-12-19 08:16:25 ERROR Database query timeout",
    "2026-12-19 08:17:30 INFO Server response normal",
    "2026-12-19 08:18:35 INFO User logout successful",
    "2026-12-19 08:19:40 WARNING Memory usage high",
    "2026-12-19 08:20:45 ERROR Server shutdown requested",
    "2026-12-19 08:21:50 INFO Server shutdown completed"
]

with open("server.log", "w") as file:
    file.write("\n".join(sample_logs))

# 2. Read and analyze the log file
with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

for line in lines:
    total_characters += len(line)
    words = line.split()
    total_words += len(words)

    for word in words:
        cleaned_word = re.sub(r"[^a-zA-Z0-9]", "", word).lower()
        if cleaned_word:
            all_words.append(cleaned_word)

    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

# 3. Find top 5 frequent words
word_frequency = Counter(all_words)
top_words = word_frequency.most_common(5)

# 4. Generate formatted report
with open("report.txt", "w") as file:
    file.write("========== SERVER LOG ANALYSIS REPORT ==========\n")
    file.write(f"Analysis Date: {datetime.now()}\n\n")

    file.write(f"Total Lines      : {total_lines}\n")
    file.write(f"Total Words      : {total_words}\n")
    file.write(f"Total Characters : {total_characters}\n\n")

    file.write("Severity Level Count:\n")
    for severity, count in severity_count.items():
        file.write(f"{severity:<10}: {count}\n")

    file.write("\nTop 5 Most Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word:<15}: {count}\n")

    file.write("\n========== END OF REPORT ==========\n")

# 5. Append execution timestamp to audit file
with open("audit.txt", "a") as file:
    file.write(f"Log analysis executed at: {datetime.now()}\n")

print("Server log generated successfully!")
print("Log analysis completed!")
print("Report saved in report.txt")
print("Execution timestamp appended to audit.txt")
