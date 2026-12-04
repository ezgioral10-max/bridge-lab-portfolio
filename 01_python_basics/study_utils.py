import random

def assign_arms(ids, arms, seed):
    random.seed(seed)
    shuffled=ids.copy()
    random.shuffle(shuffled)
    assignment = {}
    for i, p_id in enumerate(shuffled):
        assignment[p_id] = arms[i % len(arms)]
    return assignment




def pay(minutes, rate = 9.0):
    "Return payment in GBP for a given number of minutes at a given rate in GBP per hour."
    return round(minutes * rate / 60, 2)    

# oops