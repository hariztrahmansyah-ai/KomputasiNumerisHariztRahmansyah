import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4], dtype=float)
y = np.array([1, 3, 2, 5, 4], dtype=float)

n = len(x)

div_diff = np.zeros((n, n))
div_diff[:, 0] = y

for j in range(1, n):
    for i in range(n - j):
        div_diff[i][j] = (div_diff[i+1][j-1] - div_diff[i][j-1]) / (x[i+j] - x[i])

def newton_polynomial(x_data, coef, x_val):
    n = len(coef)
    result = coef[0]
    
    for i in range(1, n):
        term = coef[i]
        for j in range(i):
            term *= (x_val - x_data[j])
        result += term
        
    return result

coef = div_diff[0, :]

x_plot = np.linspace(min(x), max(x), 100)
y_plot = [newton_polynomial(x, coef, xi) for xi in x_plot]

plt.figure()
plt.plot(x_plot, y_plot, label="Polinomial Interpolasi")
plt.scatter(x, y, label="Data Asli")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Newton Interpolation")
plt.legend()
plt.grid()

plt.show()