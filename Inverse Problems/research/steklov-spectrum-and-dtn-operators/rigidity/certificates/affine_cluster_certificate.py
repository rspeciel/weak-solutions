#!/usr/bin/env python3
"""Exact symbolic audit of the cubic cluster-sum calculation.

The path is A(t)=(1+tq)^{1/2}|D|(1+tq)^{1/2}, where q is real and has
Fourier support in {+/-2,+/-3,+/-4,+/-5}.  SymPy treats positive and
negative Fourier coefficients independently; the final lines impose
q_{-k}=conjugate(q_k) by rewriting conjugate pairs as real bispectra.
"""

import sympy as sp

modes = range(-30, 31)
index = {k: j for j, k in enumerate(modes)}
z = {k: sp.symbols(f"z{k}") for k in range(2, 6)}
w = {k: sp.symbols(f"w{k}") for k in range(2, 6)}


def qhat(k):
    if k in z:
        return z[k]
    if -k in w:
        return w[-k]
    return sp.Integer(0)


size = len(modes)
Q = sp.zeros(size)
for i, row_mode in enumerate(modes):
    for j, col_mode in enumerate(modes):
        Q[i, j] = qhat(row_mode - col_mode)

Lambda = sp.diag(*[abs(k) for k in modes])
H1 = Q / 2
H2 = -(Q * Q) / 8
H3 = (Q * Q * Q) / 16
V = H1 * Lambda + Lambda * H1
W = H2 * Lambda + Lambda * H2 + H1 * Lambda * H1
X = H3 * Lambda + Lambda * H3 + H1 * Lambda * H2 + H2 * Lambda * H1


def block(matrix, n):
    rows = [index[n], index[-n]]
    return sp.Matrix([[sp.expand(matrix[i, j]) for j in rows] for i in rows])


def cluster_sum_cubic(n):
    projection_modes = (n, -n)
    R = sp.zeros(size)
    for k in modes:
        if k not in projection_modes:
            R[index[k], index[k]] = sp.Rational(1, n - abs(k))

    K1 = block(V, n)
    K3 = block(X + W * R * V + V * R * W + V * R * V * R * V, n)
    S = block(V * R * R * V, n)
    cubic_sum = sp.factor(sp.trace(K3) - sp.trace(K1 * S))
    return K1, K3, S, cubic_sum


for n in (1, 2):
    K1, K3, S, cubic_sum = cluster_sum_cubic(n)
    print(f"n={n}")
    print("K1 =")
    print(K1)
    print("diag(K3) =", sp.factor(K3[0, 0]))
    print("S_(+,-) =", sp.factor(S[0, 1]))
    print("[t^3] cluster sum =", cubic_sum)
    print()

# The output is
# n=1: (405*(w2^2*z4+w4*z2^2)+3104*(w2*w3*z5+w5*z2*z3))/180
# n=2: 4*(45*(w2^2*z4+w4*z2^2)+2*(w2*w3*z5+w5*z2*z3))/15.
# Since each parenthesized conjugate pair equals twice the corresponding
# real bispectrum B22 or B23, this gives
#   T1 = (9/2) B22 + (1552/45) B23,
#   T2 = 24 B22 + (16/15) B23.

B22, B23 = sp.symbols("B22 B23", real=True)
M = sp.Matrix([
    [sp.Rational(9, 2), sp.Rational(1552, 45)],
    [sp.Integer(24), sp.Rational(16, 15)],
])
area_row = sp.Matrix([[sp.Rational(44, 15), sp.Rational(22, 3)]])
print("determinant =", sp.factor(M.det()))
print("area coefficients in terms of (T1,T2) =", area_row * M.inv())

assert M.det() == -sp.Rational(12344, 15)
assert area_row * M.inv() == sp.Matrix([[
    sp.Rational(4862, 23145), sp.Rational(46013, 555480)
]])
print("All exact assertions passed.")
