import numpy as np
from scipy.stats import chi2

x = np.array([
    0.47, 0.13, -0.98, 0.74, -2.11, -3.36, -0.35, -2.21, 1.14, -0.13,
    1.12, 1.49, 0.77, 0.79, 1.13, -1.45, 0.92, -0.08, 0.62, -0.51
])

mu = 0
n = len(x)
alpha = 0.05

S2_tilde = np.mean((x - mu)**2)
nS2 = n * S2_tilde

chi2_left = chi2.ppf(alpha / 2, df=n)
chi2_right = chi2.ppf(1 - alpha / 2, df=n)

left = nS2 / chi2_right
right = nS2 / chi2_left

print(left, right)
