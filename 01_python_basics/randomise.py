import random

def assign_arms(ids, arms, seed):
    random.seed(seed)
    shuffled=ids.copy()
    random.shuffle(shuffled)
    assignment = {}
    for i, p_id in enumerate(shuffled):
        assignment[p_id] = arms[i % len(arms)]
    return assignment

ids = []
for i in range(1,11):
    ids.append(f"P{i:02d}")

arms = ["control", "treatment"]

result = assign_arms(ids, arms, seed=42)
print(result)




def assign_arms_stratified(participants, arms, seed, stratum="gender"):
    """Randomise to arms separately within each stratum (e.g. gender)."""
    random.seed(seed)                        

    # 1. Sort IDs into one list per stratum, e.g. {"female": [...], "male": [...]}
    groups = {}
    for p in participants:
        key = p[stratum]
        if key not in groups:                  # first time we see this gender
            groups[key] = []
        groups[key].append(p["id"])

    # 2. Within each group: shuffle, then deal arms in turn
    assignment = {}
    for key in sorted(groups):                 # fixed order -> reproducible
        shuffled = groups[key].copy()
        random.shuffle(shuffled)               # no new seed: continues the stream
        for i, pid in enumerate(shuffled):
            assignment[pid] = arms[i % len(arms)]

    return assignment


participants = [
    {"id": "P01", "gender": "female"}, {"id": "P02", "gender": "male"},
    {"id": "P03", "gender": "female"}, {"id": "P04", "gender": "male"},
    {"id": "P05", "gender": "female"}, {"id": "P06", "gender": "female"},
    {"id": "P07", "gender": "male"},   {"id": "P08", "gender": "female"},
    {"id": "P09", "gender": "male"},   {"id": "P10", "gender": "female"},
]
arms = ["control", "ai"]

result = assign_arms_stratified(participants, arms, 42)
print(result)

# Check: count each arm within each gender
for p in participants:
    p["arm"] = result[p["id"]]
for g in ["female", "male"]:
    for a in arms:
        n = sum(1 for p in participants if p["gender"] == g and p["arm"] == a)
        print(g, a, n)


