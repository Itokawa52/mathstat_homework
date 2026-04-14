import math
from scipy.stats import norm

sigma = 10
n = 100
x_bar = 249
alpha = 0.1

u_alpha_2 = norm.ppf(alpha / 2)
u_1_alpha_2 = norm.ppf(1 - alpha / 2)

se = sigma / math.sqrt(n)

left = x_bar - u_1_alpha_2 * se
right = x_bar - u_alpha_2 * se

print(left, right)
