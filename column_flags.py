import csv
import re
import sys

csv.field_size_limit(sys.maxsize)

input_file = "molst.csv"
output_file = "molst_with_flags.csv"

with open(input_file, "r", newline="", encoding="utf-8-sig") as infile, \
     open(output_file, "w", newline="", encoding="utf-8") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["FLAG_CPR", "FLAG_CHEST_COMPRESSION"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        note = row["NOTE_TEXT"].upper() if row["NOTE_TEXT"] else ""
        row["FLAG_CPR"] = 1 if re.search(r"\bCPR\b", note) else 0
        row["FLAG_CHEST_COMPRESSION"] = 1 if re.search(r"CHEST\s+COMPRESSION", note) else 0
        writer.writerow(row)

print(f"Done. Output saved to {output_file}")
