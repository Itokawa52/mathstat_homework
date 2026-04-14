import math
from scipy.stats import norm

n = 10000
s = 4000
p = s/n
alpha = 0.05

u_alpha_2 = norm.ppf(alpha / 2)
u_1_alpha_2 = norm.ppf(1 - alpha / 2)

se = math.sqrt((p * (1 - p))/n)

left = p + u_alpha_2 * se
right = p + u_1_alpha_2 * se
print(left, right)