import numpy as np
import matplotlib.pyplot as plt

x = np.array([0.24, 0.65, 0.95, 1.24, 1.73, 2.01, 2.23, 2.52])
y = np.array([0.23, -0.23, -1.1, -0.45, 0.27, 0.1, -0.29, 0.24])

A = np.vstack([np.ones(len(x)), x, x**2]).T

coef = np.linalg.lstsq(A, y, rcond=None)[0]
a0, a1, a2 = coef

xx = np.linspace(min(x), max(x), 100)
yy = a0 + a1*xx + a2*(xx**2)

plt.scatter(x, y, label="Data")
plt.plot(xx, yy, label="Quadratic Fit")
plt.legend()
plt.grid()
plt.title("Quadratic Regression")
plt.show()

print("a0 =", a0)
print("a1 =", a1)
print("a2 =", a2)