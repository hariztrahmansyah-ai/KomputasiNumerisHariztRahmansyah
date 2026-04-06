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
    print(f"\n=== Pivot kolom {i+1} ===")

    if A[i][i] == 0:
        for j in range(i+1, n):
            if A[j][i] != 0:
                print(f"Tukar baris {i+1} dengan baris {j+1}")
                A[[i, j]] = A[[j, i]]
                print_matrix(A, step)
                step += 1
                break

    pivot = A[i][i]
    print(f"\nBagi baris {i+1} dengan {pivot:.4f}")
    A[i] = A[i] / pivot
    print_matrix(A, step)
    step += 1

    for j in range(n):
        if j != i:
            ratio = A[j][i]
            print(f"\nR{j+1} = R{j+1} - ({ratio:.4f}) * R{i+1}")
            A[j] = A[j] - ratio * A[i]
            print_matrix(A, step)
            step += 1

print("\n=== HASIL AKHIR ===")
print_matrix(A, "akhir")

print("\nSolusi:")
print(f"x = {A[0][3]:.4f}")
print(f"y = {A[1][3]:.4f}")
print(f"z = {A[2][3]:.4f}")