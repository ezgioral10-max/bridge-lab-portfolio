import random
import csv
import json


from pathlib import Path

from study_utils import assign_arms


def make_fake_data(count=200, seed=42):
    random.seed(seed)

    ids = [f"P{i:03d}" for i in range(1, count + 1)]
    arms = assign_arms(ids, ["control", "treatment"], seed)

    completed = [True] * round(count * 0.90) + [False] * (count - round(count * 0.90))
    random.shuffle(completed)

    countries = ["USA", "Norway", "Turkiye", "China", "Brasil"]
    participants = []

    for participant_id, is_completed in zip(ids, completed):
        participants.append(
            {
                "id": participant_id,
                "arm": arms[participant_id],
                "age": random.randint(18, 70),
                "country": random.choice(countries),
                "minutes": round(random.gauss(12, 3)),
                "completed": is_completed,
                "score": random.randint(0, 10),
            }
        )

    return participants


participants = make_fake_data()


data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

fieldnames = participants[0].keys()

with open(data_dir / "fake_study.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(participants)

with open(data_dir / "fake_study.json", "w", encoding="utf-8") as f:
    json.dump(participants, f, indent=2, ensure_ascii=False)