import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4], dtype=float)
y = np.array([1, 3, 2, 5, 4], dtype=float)

n = len(x)

def lagrange_polynomial(x_data, y_data, x_val):
    n = len(x_data)
    result = 0.0
    
    for i in range(n):
        term = y_data[i]
        for j in range(n):
            if j != i:
                term *= (x_val - x_data[j]) / (x_data[i] - x_data[j])
        result += term
        
    return result

x_test = 1.5
y_test = lagrange_polynomial(x, y, x_test)
print(f"Nilai interpolasi di x = {x_test} adalah {y_test}")

x_plot = np.linspace(min(x), max(x), 100)
y_plot = [lagrange_polynomial(x, y, xi) for xi in x_plot]

plt.figure()
plt.plot(x_plot, y_plot, label="Polinomial Interpolasi (Lagrange)")
plt.scatter(x, y, label="Data Asli")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Lagrange Interpolation")
plt.legend()
plt.grid()

plt.show()