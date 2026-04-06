import numpy as np

def jacobi(x_old):
    x = -9 - 8*x_old[1] + 2*x_old[2]
    y = (-50 + 2*x_old[0] + 9*x_old[2]) / 4
    z = (24.5 - 10*x_old[0] + 3*x_old[1]) / 6
    return np.array([x, y, z])

x_old = np.array([0.0, 0.0, 0.0])

max_iter = 20
toleransi = 0.01

error_list = []

print("Iterasi Jacobi:\n")

for i in range(1, max_iter + 1):
    x_new = jacobi(x_old)

    error = np.abs((x_new - x_old) / (x_new + 1e-10)) * 100
    max_error = np.max(error)

    error_list.append(max_error)

    print(f"Iterasi {i}:")
    print(f"x = {x_new[0]:.4f}, y = {x_new[1]:.4f}, z = {x_new[2]:.4f}")
    print(f"Error max (%) = {max_error:.6f}\n")

    x_old = x_new

# Evaluasi Hasil Iterasi
print("=== ANALISIS KONVERGENSI ===")

if error_list[-1] < toleransi:
    print("Metode KONVERGEN (error akhir < toleransi)")

elif error_list[-1] > error_list[0]:
    print("Metode DIVERGEN (error membesar)")

else:
    print("Metode TIDAK KONVERGEN (tidak stabil / stagnan)")

print("\nHasil akhir:")
print(f"x = {x_new[0]:.4f}")
print(f"y = {x_new[1]:.4f}")
print(f"z = {x_new[2]:.4f}")