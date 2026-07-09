import numpy as np

def cholesky(A):
    n = len(A)
    L = np.zeros_like(A)  
    for j in range(n):
        for i in range(j, n):
            if i!=j:
                L[i][j] = (A[i][j] - np.dot(L[i][:j], L[j][:j]))/L[j][j]
            else:
                L[i][j] = np.sqrt(A[i][i] - np.dot(L[i][:j], L[i][:j]))
            
    return L

A = np.array([[4, 2, -4], [2, 10, 4], [-4, 4, 9]], dtype=float)
B = np.array([[4, 1, 1, 1], [1, 8, 2, -3], [-1, 2, 10, 5], [1, -3, 5, 12]], dtype=float)

M2 = cholesky(B)
print(M2)


    