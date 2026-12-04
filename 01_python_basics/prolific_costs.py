n = int(input("Sample size: "))
time = 12
fee_rate = 9
print(f"Pay per participant: ${fee_rate/60*time:.2f}")
print(f"Total pay: ${n*fee_rate/60*time:.2f}")
