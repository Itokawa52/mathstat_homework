import numpy as np
import scipy.stats as st

data_1 = np.array([ 0.02791902,  2.05437071,  0.25922825,  0.28804031, -1.37901931,
       -0.6165968 ,  0.23968621,  1.13174037,  1.5931791 ,  0.55951194,
        0.11312853,  0.30834746,  1.34122441,  1.01326923, -1.56010648,
       -0.2732356 , -0.53203901,  0.62049159, -0.03637493,  1.15422193])

data_2 = np.array([1.61157704, 3.11697724, 1.48042953, 2.12773286, 0.35857949,
       2.66909643, 1.28285034, 1.82206934, 1.89124477, 0.99589769,
       0.47061394, 2.13039275, 1.49465608, 1.98977287, 1.94549303,
       1.91126376, 3.0253127 , 0.94283443, 1.29550458, 2.31911691])

def credible_interval_mu(data, alpha=0.05):
    n = len(data)
    xbar = np.mean(data)

    post_mean = n * xbar / (n + 1)
    post_sd = np.sqrt(1 / (n + 1))

    posterior = st.norm(loc=post_mean, scale=post_sd)
    phi_L = posterior.ppf(alpha / 2)
    phi_R = posterior.ppf(1 - alpha / 2)

    phi_L = float(round(phi_L, 2))
    phi_R = float(round(phi_R, 2))
    return phi_L, phi_R


print('left: {0[0]} right: {0[1]}'.format(credible_interval_mu(data_1)))
print('left: {0[0]} right: {0[1]}'.format(credible_interval_mu(data_2)))
