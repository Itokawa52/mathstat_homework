import numpy as np
import scipy.stats as st

data = np.array([0.47, 0.13, -0.98, 0.74, -2.11, -3.36, -0.35, -2.21, 1.14, -0.13,
                 1.12, 1.49, 0.77, 0.79, 1.13, -1.45, 0.92, -0.08, 0.62, -0.51])

n = len(data)
sum_sq = np.sum(data**2)

alpha = 0.05

alpha_post = 4 + n/2
beta_post = 2 + sum_sq/2

posterior_lambda = st.gamma(a=alpha_post, scale=1/beta_post)

lambda_L = posterior_lambda.ppf(alpha / 2)
lambda_R = posterior_lambda.ppf(1 - alpha / 2)

sigma2_L = 1 / lambda_R
sigma2_R = 1 / lambda_L

print("95% credible interval for sigma^2:", [float(round(sigma2_L, 2)), float(round(sigma2_R, 2))])