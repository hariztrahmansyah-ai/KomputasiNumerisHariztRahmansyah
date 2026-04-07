import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4], dtype=float)
y = np.array([1, 3, 2, 5, 4], dtype=float)

n = len(x)

# NEWTON INTERPOLATION
div_diff = np.zeros((n, n))
div_diff[:, 0] = y

for j in range(1, n):
    for i in range(n - j):
        div_diff[i][j] = (div_diff[i+1][j-1] - div_diff[i][j-1]) / (x[i+j] - x[i])

coef = div_diff[0, :]

def newton_polynomial(x_data, coef, x_val):
    result = coef[0]
    for i in range(1, len(coef)):
        term = coef[i]
        for j in range(i):
            term *= (x_val - x_data[j])
        result += term
    return result


# LAGRANGE INTERPOLATION
def lagrange_polynomial(x_data, y_data, x_val):
    result = 0.0
    n = len(x_data)
    
    for i in range(n):
        term = y_data[i]
        for j in range(n):
            if j != i:
                term *= (x_val - x_data[j]) / (x_data[i] - x_data[j])
        result += term
        
    return result

x_plot = np.linspace(min(x), max(x), 200)

y_newton = [newton_polynomial(x, coef, xi) for xi in x_plot]
y_lagrange = [lagrange_polynomial(x, y, xi) for xi in x_plot]

plt.figure()

plt.plot(x_plot, y_newton, label="Newton")
plt.plot(x_plot, y_lagrange, linestyle='--', label="Lagrange")
plt.scatter(x, y, label="Data Asli")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Perbandingan Newton vs Lagrange Interpolation")
plt.legend()
plt.grid()

plt.show()