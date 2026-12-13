"""Parameter checks for UNIFORM_TAIL.md. No asymptotic claims are tested."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, exp, log, prod

s = F(3, 4)
c = F(3, 2)
j_rate = F(1, 5)
level = F(1, 5)
assert 1 - j_rate/(c*level) == F(1, 3)
assert level + F(1, 25) < F(1, 4)
low = 3-2*s-c*log(1/s)-1
high = j_rate*log(c-j_rate)
assert min(low, high) > .05
assert .05/2 > 1/50
assert .5*log(1.5)-1/6 > 1/300
print(f'Extra exponents: low={low:.8f} high={high:.8f}')

# Check the exact divisor-cover inequality on finite log-size vectors.
def check_cover(xs, j):
    k = len(xs)
    assert sum(xs) <= 1 and j <= k*level
    good = sum(sum(v) <= level for v in combinations(xs, j))
    assert good >= (1-F(j,k)/level)*comb(k,j)

for k in range(8, 25):
    for m in range(1,k+1):
        xs = [F(1,2*k)]*k
        for i in range(m):
            xs[i] += F(1,2*m)
        check_cover(xs, k*2//15)
for t in range(5, 201):
    j = t//5
    k = (3*t+1)//2
    ratio = F(t**j, prod(range(k-j+1, k+1)))
    assert float(ratio) <= 1.31*exp(-.05*t)
print('Subset coverage and factorial ratios passed.')
