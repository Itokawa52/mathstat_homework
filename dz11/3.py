import numpy as np
from scipy.stats import t

data = [1380, 1344, 1356, 1291, 1308, 1271, 1371, 1430, 1381, 1457,
        1492, 1240, 1256, 1466, 1214, 1448, 1510, 1395, 1507, 1264,
        1293, 1251, 1380, 1386, 1411, 1434, 1302, 1529, 1352, 1494,
        1348, 1464, 1286, 1345, 1491, 1259, 1541, 1214, 1310, 1286]

mu0 = 1222
alpha = 0.03

n = len(data)
x_mean = np.mean(data)
s = np.std(data, ddof=1)

T =  np.sqrt(n) * (x_mean - mu0) / s

left = t.ppf(1 - alpha, df = n - 1)


if left < T:
    print("H0 отвергается")
else:
    print("Нет оснований отвергать H0")



