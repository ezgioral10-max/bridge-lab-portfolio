from math import ceil
z_alpha = 1.96  # for a 95% confidence level
z_beta = 0.84  # for a power of 80%
delta = float(input("Effect Size: "))
n = ceil(2*(z_alpha + z_beta)**2 / (delta**2))
print(f"{n} participants per group")
print(f"{2 * n} participants total")