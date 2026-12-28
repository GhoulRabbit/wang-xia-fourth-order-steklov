"""Reproduce the explicit surface bound with rational arithmetic. Python 3.9+."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt


def sqrt_upper(value):
    value = Q(value)
    n = 10**14
    k = isqrt(value.numerator * n**2 // value.denominator)
    return Q(k + (k*k*value.denominator != value.numerator*n*n), n)


def up3(value):
    return Q(-(-value*1000 // 1), 1000)


def fmt(value):
    # Display only. All tests, including equality with the table, use fractions.
    return f"{float(value):.3f}"


e2 = Q(1, 20000)
c2 = 1-e2/3
a = Q("0.0082")
b = Q("0.007072")
assert b*b*c2 > e2
assert 3*a*a*c2 > 4*e2
assert c2/(2*(1+e2)) > Q("0.49995")
assert Q("0.576")**2 > Q(8, 9)*Q("0.61")**2
# Machin's formula. (5+i)^4 (239-i) has equal positive coordinates.
# Its angle is between 0 and 1 radian. Bound each arctangent by
# consecutive partial sums of the alternating Taylor series.
assert (476*239+480,480*239-476)==(114244,114244)
def atan_interval(d):
    lower = sum(Q((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(12))
    return lower, lower + Q(1,25*d**25)


l5,u5 = atan_interval(5)
l239,u239 = atan_interval(239)
pi_lower,pi_upper = 16*l5-4*u239,16*u5-4*l239
assert Q("3.14159265") < pi_lower < pi_upper < Q("3.142")
root_lower = Q(isqrt(1378081*10**28), 10**14)
assert 11079-9*root_lower < Q("2.002058")*26*Q("3.14159265")**2
assert 336 < Q("2.003")*17*pi_lower**2

# Arclength is divided by pi. Check the trigonometric constants by exact moments.
def cosine_moment(k):
    return Q(2*comb(2*k, k), 4**k)


assert cosine_moment(1)==1 and cosine_moment(2)==Q(3,4)
assert cosine_moment(2)-cosine_moment(3)==Q(1,8)
assert (Q(8,3)**2)*Q(1,8)==Q(8,9)
# The linearized boundary polynomial is 10g^3-8g=(5 cos(3s)-cos(s))/2.
assert (Q(5,2)*4, -Q(5,2)*3-Q(1,2))==(10, -8)
assert (Q(25*9+1,4)-Q(25+1,4), Q(25+1,4))==(50,Q(13,2))

# For r in [0,1] integrate r^i(1-r)^j.  The Jacobian ratio leaves
# the integral (1-u)^(i+j) times this beta factor after rescaling.
def beta(i,j):
    return Q(factorial(i)*factorial(j), factorial(i+j+1))


# Taylor remainder squared and both cross terms.
assert beta(2,1)*beta(0,3)==Q(1,48)
assert beta(2,1)*beta(0,3)/2==Q(1,96)
assert beta(1,2)==Q(1,12) and beta(1,1)==Q(1,6)
assert 2*beta(1,2)**2*beta(0,7)==Q(1,24)**2
assert 2*beta(1,1)**2*beta(0,5)==Q(1,108)
assert (beta(0,3),2*beta(0,2),beta(0,1))==(Q(1,4),Q(2,3),Q(1,2))


def normal_bounds(x, d):
    # Also valid for upper bounds x_0>=x and d_0>=x-z. We use V<=G.
    G = a * sqrt_upper(x)
    lower = Q("0.49995")*(1-x)
    upper = (Q(1, 4) + Q(7, 6)*G +
             (Q(1, 24) + sqrt_upper(G/108))*sqrt_upper(d/(1-x)) +
             d/(96*(1-x)))
    return lower, upper


for x, d, upper_target, lower_target in [
        (".390", ".390", ".302", ".304"),
        (".415", ".195", ".288", ".292")]:
    lower, upper = normal_bounds(Q(x), Q(d))
    assert upper < Q(upper_target) < Q(lower_target) < lower
    print("Normal comparison", x, d, "upper <", upper_target, "lower >", lower_target)


def step(x, z):
    G = a*sqrt_upper(x)
    V = a*sqrt_upper(z)
    P = up3(sqrt_upper(1+2*G+z))
    B = up3(1+sqrt_upper(Q("3.142")*sqrt_upper(z*V)))
    E = up3(sqrt_upper(2+4*G+2*V+z))
    X = up3(Q(2, 3)*P+sqrt_upper(Q(4, 9)*P*P+Q("0.576")*P))
    Z = up3(sqrt_upper(B*B*x/8)+sqrt_upper(B*B*x/8+X*E/2))
    A = up3(2*B*P+X if x==1 else B*X*sqrt_upper(1/(1-x)))
    C = up3(sqrt_upper(2*B*B*Z*Z+Q(4, 3)*A*A))
    new_x = up3(4*b*C+4*a*(sqrt_upper(50+Q(13, 2)*x)+sqrt_upper(z)))
    return [P, B, E, X, Z, A, C, new_x]


rows = [
    "1     1     1.420 1.534 1.747 2.256 2.048 6.613 8.835 .530",
    ".540  .540  1.246 1.424 1.606 2.018 1.696 4.237 5.967 .433",
    ".440  .440  1.205 1.393 1.573 1.961 1.611 3.651 5.277 .410",
    ".415  .220  1.110 1.303 1.500 1.830 1.506 3.118 4.546 .383",
]
previous = Q(1)
for row in rows:
    x, z, *targets = map(Q, row.split())
    assert previous <= x
    if z < x:
        assert x==Q(".415") and z==Q(".220") and x-z==Q(".195")
    actual = step(x, z)
    assert actual == targets, (targets, actual)
    print(" ".join(map(fmt, [x, z]+actual)))
    previous = actual[-1]
assert previous < Q(".390")
print("All certified inequalities hold. Coefficient:", 2+2*e2)
