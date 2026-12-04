import csv

with open("data/fake_study.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    row["age"] = int(row["age"])
    row["minutes"] = int(row["minutes"])
    row["score"] = int(row["score"])

for arm in ["control", "treatment"]:
    in_arm = [row for row in rows if row["arm"] == arm]
    done = [row for row in in_arm if row["completed"] == "True"]
    print(f"{arm}: {len(done) / len(in_arm):.1%}")