import numpy as np
import matplotlib.pyplot as plt

x = np.array([0.24, 0.65, 0.95, 1.24, 1.73, 2.01, 2.23, 2.52])
y = np.array([0.23, -0.23, -1.1, -0.45, 0.27, 0.1, -0.29, 0.24])

g1 = np.log(x)
g2 = np.cos(x)
g3 = np.exp(x)

A = np.vstack([g1, g2, g3]).T

coef = np.linalg.lstsq(A, y, rcond=None)[0]
a, b, c = coef

xx = np.linspace(min(x), max(x), 100)
yy = a*np.log(xx) + b*np.cos(xx) + c*np.exp(xx)

plt.scatter(x, y, label="Data")
plt.plot(xx, yy, label="Nonlinear Fit")
plt.legend()
plt.grid()
plt.title("Nonlinear Regression")
plt.show()

print("a =", a)
print("b =", b)
print("c =", c)