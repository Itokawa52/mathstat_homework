import math
from scipy.stats import norm

n = 747
X = 60
p0 = 0.25

p_hat = X / n

ro = (p_hat - p0) / math.sqrt(p0 * (1 - p0) / n)

def is_H0_bad(alpha):
    right = norm.ppf(alpha)
    if ro < right:
        print(f"H0 отвергается при {alpha}")
    else:
        print(f"Нет оснований отвергать H0 при {alpha}")

is_H0_bad(0.05)
is_H0_bad(0.02)