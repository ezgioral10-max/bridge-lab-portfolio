import statistics

participants = [
    {"id": "P01", "arm":"control", "minutes": 10, "completed": True, "score": 5},
    {"id": "P02", "arm":"treatment", "minutes": 15, "completed": False, "score": 12},
    {"id": "P03", "arm":"control", "minutes": 12, "completed": True, "score": 25},
    {"id": "P04", "arm":"treatment", "minutes": 18, "completed": True, "score": 9},
    {"id": "P05", "arm":"control", "minutes": 14, "completed": False, "score": 8}
]



for p in participants:
    if not p["completed"]:
        print(p["id"], "no payment")
    elif p["score"] >= 8:
        print(p["id"], "base pay + bonus")
    else:
        print(p["id"], "base pay only")   


def pay(minutes, rate = 9.0):
    "Return payment in GBP for a given number of minutes at a given rate in GBP per hour."
    return round(minutes * rate / 60, 2)           

BONUS = 0.50
for p in participants:
    if not p["completed"]:
        amount = 0.00
    elif p["score"] >= 8:
        amount = pay(p["minutes"]) + BONUS
    else:
        amount = pay(p["minutes"])
    p["amount"] = round(amount, 2)
    print(p["id"], "payment:", p["amount"], "GBP")

total = sum(p["amount"] for p in participants)
print(f"Total cost: {total:.2f} GBP")



completers = [p for p in participants if p["completed"]==True]
print(f"Number of completers: {len(completers)}")
print(f"IDs of completers: {[p['id'] for p in completers]}")




median_score = statistics.median([p["score"] for p in participants])
above_median = [p for p in participants if p["score"] > median_score]



print(f"Median score: {median_score}")
print(f"Number of participants above median score: {len(above_median)}")
print(f"IDs of participants above median score: {[p['id'] for p in above_median]}")