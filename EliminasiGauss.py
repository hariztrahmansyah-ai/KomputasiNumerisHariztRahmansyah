import numpy as np

A = np.array([
    [1, 8, -2, -9],
    [-2, 4, -9, -50],
    [10, -3, 6, 24.5]
], dtype=float)

n = len(A)

for i in range(n):
    if A[i][i] == 0:
        for j in range(i+1, n):
            if A[j][i] != 0:
                A[[i, j]] = A[[j, i]]
                break
    
    for j in range(i+1, n):
        ratio = A[j][i] / A[i][i]
        A[j] = A[j] - ratio * A[i]

x = np.zeros(n)

for i in range(n-1, -1, -1):
    x[i] = A[i][n]
    for j in range(i+1, n):
        x[i] -= A[i][j] * x[j]
    x[i] = x[i] / A[i][i]

print("Hasil solusi:")
print(f"x = {x[0]:.4f}")
print(f"y = {x[1]:.4f}")
print(f"z = {x[2]:.4f}")