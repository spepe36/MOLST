import csv

input_file = "molst_with_code_status_matched_only_withExp11.csv"
output_file = "molst_with_code_status_matched_only_withExp11_deduped.csv"

seen = set()
total = 0
kept = 0

with open(input_file, "r", newline="", encoding="utf-8") as infile, \
     open(output_file, "w", newline="", encoding="utf-8") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    header = next(reader)
    writer.writerow([header[0]])

    for row in reader:
        total += 1
        key = row[0]
        if key not in seen:
            seen.add(key)
            writer.writerow([key])
            kept += 1

print(f"Before: {total} rows")
print(f"After:  {kept} rows")
print(f"Removed: {total - kept} duplicates")
print(f"Saved to {output_file}")
