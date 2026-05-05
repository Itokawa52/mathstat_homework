from scipy.stats import norm

n = 25
x_mean = 0.85
alpha = 0.05
depression = 4
mu = 0
def ro(n, mean, mu, depr):
    return (n / depr) ** 0.5 * (mean - mu)

ro = ro(n, x_mean, mu, depression)

left = norm.ppf(1 - alpha)
if left < ro:
    print("H0 фигня")
else:
    print("H0 не фигня")