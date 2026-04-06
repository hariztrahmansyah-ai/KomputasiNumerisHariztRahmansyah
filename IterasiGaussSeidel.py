import numpy as np

x = np.array([0.0, 0.0, 0.0])

max_iter = 20
toleransi = 0.01

error_list = []

print("Iterasi Gauss-Seidel:\n")

for i in range(1, max_iter + 1):
    x_old = x.copy()

    x[0] = -9 - 8*x[1] + 2*x[2]
    x[1] = (-50 + 2*x[0] + 9*x[2]) / 4
    x[2] = (24.5 - 10*x[0] + 3*x[1]) / 6

    error = np.abs((x - x_old) / (x + 1e-10)) * 100
    max_error = np.max(error)

    error_list.append(max_error)

    print(f"Iterasi {i}:")
    print(f"x = {x[0]:.4f}, y = {x[1]:.4f}, z = {x[2]:.4f}")
    print(f"Error max (%) = {max_error:.6f}\n")

#Evaluasi Hasil Iterasi
print("=== ANALISIS KONVERGENSI ===")

if error_list[-1] < toleransi:
    print("Metode KONVERGEN (error akhir < toleransi)")

elif error_list[-1] > error_list[0]:
    print("Metode DIVERGEN (error bertambah)")

else:
    print("Metode TIDAK KONVERGEN")

print("\nHasil akhir:")
print(f"x = {x[0]:.4f}")
print(f"y = {x[1]:.4f}")
print(f"z = {x[2]:.4f}")