import sympy as sp
import numpy as np 

#Question A
data = np.loadtxt("input.csv", delimiter=",")

a1, a2, a3, a4, a5 = [sp.nsimplify(value) for value in data[:, 0]]
x = sp.Symbol("x")
f = a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x)

print("f(x) =", f)

ai = f.subs(x, 7)
print("ai. f(7) =", ai, "=" , ai.evalf())

aii = sp.diff(f, x, 2)
print("aii. d^2f/dx^2 =", aii)

aiii = sp.integrate(f, (x, sp.pi, 2 * sp.sqrt(10)))
print("aiii. Integral =", aiii, "=", aiii.evalf())

#Question B

A = data[:, 1:6]
print("Matrix A:", A)

bi = np.linalg.matrix_power(A, 4)
print("i. A^4:", bi)

bii = np.linalg.det(A)
print("ii. det(A) =", bii)

biii = np.linalg.inv(A)
print("iii. A^-1:", biii)

biv, bv = np.linalg.eig(A)
print("iv. Eigenvalues of A:", biv)
print("v. Eigenvectors of A (columns correspond to eigenvalues):", bv)
