from scipy.stats import chi2


mu = 100
alpha = 0.05
n = 25
s_i = 13.5
s = (n-1)/n * s_i
depr = 9
ro = n * s / depr

left = chi2.ppf(1 - alpha, df=n)

if left < ro:
    print("H0 фигня")
else:
    print("H0 не фигня")