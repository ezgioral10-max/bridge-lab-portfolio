import csv

with open("data/fake_study.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

print(len(rows))
print(rows[0])


good_rows = []

skipped_ids = []

for row in rows:
    try:
        row["age"] = int(row["age"])
        row["minutes"] = int(row["minutes"])
        row["score"] = int(row["score"])
    except ValueError:
        skipped_ids.append(row["id"])
        continue
    if row["minutes"] < 0:
        skipped_ids.append(row["id"])
    else:
        good_rows.append(row)

print(len(good_rows))
print(len(skipped_ids))

with open("data/skipped.txt", "w", encoding="utf-8") as f:
    for p_id in skipped_ids:
        f.write(p_id + "\n")