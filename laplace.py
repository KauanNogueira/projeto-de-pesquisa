import numpy as np
import matplotlib.pyplot as plt

n = 100
m = n - 2
T = (np.ones((n,n)))
T = T.astype(float)

T[0, :] = 0
T[-1, :] = 0
T[:, 0] = 0
T[:, -1] = 100

tolerance = 1e-1
max_error = 1.0
i = 0

while max_error > tolerance:
    T_old = T.copy()
    
    T[1:-1, 1:-1] = 0.25 * (T_old[:-2, 1:-1] + T_old[2:, 1:-1] + T_old[1:-1, :-2] + T_old[1:-1, 2:])
    max_error = np.max(np.abs(T - T_old))
    i += 1

plt.figure(figsize=(8, 6))
plt.contourf(T, cmap='inferno', levels=100)
plt.colorbar(label='Temperatura (°C)')
plt.title(f'Solução da Equação de Laplace (Placa 2D) após {i} iterações')
plt.gca().invert_yaxis()
plt.show()