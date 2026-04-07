from math import comb
import numpy as np
import scipy.stats as st

# дано из задания 2

data = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
n = len(data)
x = sum(data)
print(f'p с крышечкой: {x/n}')

# 1 а

# правдоподобие для p=0.05 и p=0.10 соответственно

lik_005 = st.binom.pmf(5, 100, 0.05)
lik_010 = st.binom.pmf(5, 100, 0.10)

def get_bayes(likelihood, p):
    return likelihood * p

def normalize(post1, post2):
    norm = post1 + post2
    post1 /= norm
    post2 /= norm
    return post1, post2

def print_res(experiment_name, res1, res2):
    print(experiment_name)
    print(f'вероятность того, что поставщик прав: {post_1a_005}')
    print(f'вероятность того, что потребитель прав: {post_1a_010}')

# 0.5 = P(p = p_j)
# нормируем
post_1a_005, post_1a_010 = normalize(get_bayes(lik_005, 0.5),
                                     get_bayes(lik_010, 0.5))
print_res('верим поставщику', post_1a_005, post_1a_010)

# 1 б

post_1b_005, post_1b_010 = normalize(get_bayes(lik_005, 0.1),
                                     get_bayes(lik_010, 0.9))

print_res('верим покупателю', post_1b_005, post_1a_010)