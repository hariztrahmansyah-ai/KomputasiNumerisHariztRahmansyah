import numpy as np

def print_matrix(A, step):
    print(f"\nMatriks setelah langkah {step}:")
    for row in A:
        print(["{:.4f}".format(x) for x in row])

A = np.array([
    [1, 8, -2, -9],
    [-2, 4, -9, -50],
    [10, -3, 6, 24.5]
], dtype=float)

n = len(A)

print("Matriks awal:")
print_matrix(A, "awal")

step = 1

for i in range(n):
    print(f"\n=== Eliminasi kolom {i+1} ===")

    if A[i][i] == 0:
        for j in range(i+1, n):
            if A[j][i] != 0:
                print(f"Tukar baris {i+1} dengan baris {j+1}")
                A[[i, j]] = A[[j, i]]
                print_matrix(A, step)
                step += 1
                break

    for j in range(i+1, n):
        ratio = A[j][i] / A[i][i]
        print(f"\nR{j+1} = R{j+1} - ({ratio:.4f}) * R{i+1}")
        A[j] = A[j] - ratio * A[i]
        print_matrix(A, step)
        step += 1

x = np.zeros(n)

print("\n=== Back Substitution ===")

for i in range(n-1, -1, -1):
    print(f"\nMenghitung variabel ke-{i+1}")

    x[i] = A[i][n]
    print(f"Mulai dari: {x[i]:.4f}")

    for j in range(i+1, n):
        print(f"Kurangi {A[i][j]:.4f} * {x[j]:.4f}")
        x[i] -= A[i][j] * x[j]

    print(f"Bagi dengan {A[i][i]:.4f}")
    x[i] = x[i] / A[i][i]

    print(f"Hasil x[{i}] = {x[i]:.4f}")

print("\n=== HASIL AKHIR ===")
print(f"x = {x[0]:.4f}")
print(f"y = {x[1]:.4f}")
print(f"z = {x[2]:.4f}")