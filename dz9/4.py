import math
from scipy.stats import norm

sigma = 20
Delta = 15
alpha = 0.1

u = norm.ppf(1 - alpha / 2)
n = (u * sigma / Delta) ** 2

print(math.ceil(n))
