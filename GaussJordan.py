import numpy as np

# Matriks augmented
A = np.array([
    [1, 8, -2, -9],
    [-2, 4, -9, -50],
    [10, -3, 6, 24.5]
], dtype=float)

n = len(A)

# Gauss-Jordan tanpa print
for i in range(n):
    # Pivoting
    if A[i][i] == 0:
        for j in range(i+1, n):
            if A[j][i] != 0:
                A[[i, j]] = A[[j, i]]
                break

    # Normalisasi pivot
    A[i] = A[i] / A[i][i]

    # Eliminasi semua baris
    for j in range(n):
        if j != i:
            A[j] = A[j] - A[j][i] * A[i]

# Output hasil
print("Hasil solusi:")
print(f"x = {A[0][3]:.4f}")
print(f"y = {A[1][3]:.4f}")
print(f"z = {A[2][3]:.4f}")