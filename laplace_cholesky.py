import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import cho_factor, cho_solve

n = 10
m = n - 2
n_unknowns = m*m
A = np.zeros((n_unknowns, n_unknowns), dtype=float)


for i in range(n_unknowns):

    A[i, i] = 4
    
    if i % m != m - 1:
        A[i, i+1] = -1.0
        A[i+1, i] = -1.0

    if i + m < n_unknowns:
        A[i, i+m] = -1.0
        A[i+m, i] = -1.0

T_up = 10000
T_right = -10000
T_down = 10000
T_left = -10000

T = np.zeros((n, n))
T[0, :] = T_up
T[-1, :] = T_down
T[:, 0] = T_left
T[:, -1] = T_right


b = np.zeros(n_unknowns, dtype=float)
for i in range(n_unknowns):
    if i < m:
        b[i] += T_up
    if i >= n_unknowns - m:
        b[i] += T_down
    if i % m == m - 1:
        b[i] += T_right
    if i % m == 0:
        b[i] += T_left

c, lower = cho_factor(A)
x = cho_solve((c, lower), b)

x = x.reshape((m,m))
T[1:-1, 1:-1] = x

plt.figure(figsize=(8, 6))
plt.contourf(T, cmap='inferno', levels=100)
plt.colorbar(label='Temperature (C)')
plt.title('Laplace Equation Solution (2D Plate) via Dense Cholesky')
plt.gca().invert_yaxis()
plt.show()
