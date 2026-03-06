import re

log_file = "sample.log"

error_count = 0
warning_count = 0
critical_count = 0

errors = []
warnings = []
criticals = []

with open(log_file, "r") as file:
    for line in file:
        if re.search("ERROR", line):
            error_count += 1
            errors.append(line)

        elif re.search("WARNING", line):
            warning_count += 1
            warnings.append(line)

        elif re.search("CRITICAL", line):
            critical_count += 1
            criticals.append(line)

report = f"""
Log Analysis Report
-------------------
Errors: {error_count}
Warnings: {warning_count}
Critical: {critical_count}

Error Logs:
{''.join(errors)}

Warning Logs:
{''.join(warnings)}

Critical Logs:
{''.join(criticals)}
"""

with open("report.txt", "w") as file:
    file.write(report)

print("Log analysis complete. Report generated in report.txt")