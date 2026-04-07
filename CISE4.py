import numpy as np
import matplotlib.pyplot as plt

x = np.array([0.24, 0.65, 0.95, 1.24, 1.73, 2.01, 2.23, 2.52])
y = np.array([0.23, -0.23, -1.1, -0.45, 0.27, 0.1, -0.29, 0.24])

# LINEAR REGRESSION
A_lin = np.vstack([np.ones(len(x)), x]).T
coef_lin = np.linalg.lstsq(A_lin, y, rcond=None)[0]

# QUADRATIC REGRESSION
A_quad = np.vstack([np.ones(len(x)), x, x**2]).T
coef_quad = np.linalg.lstsq(A_quad, y, rcond=None)[0]

# NONLINEAR REGRESSION
g1 = np.log(x)
g2 = np.cos(x)
g3 = np.exp(x)

A_nonlin = np.vstack([g1, g2, g3]).T
coef_nonlin = np.linalg.lstsq(A_nonlin, y, rcond=None)[0]

xx = np.linspace(min(x), max(x), 100)

y_lin = coef_lin[0] + coef_lin[1]*xx
y_quad = coef_quad[0] + coef_quad[1]*xx + coef_quad[2]*xx**2
y_nonlin = coef_nonlin[0]*np.log(xx) + coef_nonlin[1]*np.cos(xx) + coef_nonlin[2]*np.exp(xx)

plt.scatter(x, y, color='black', label='Data')
plt.plot(xx, y_lin, label='Linear')
plt.plot(xx, y_quad, label='Quadratic')
plt.plot(xx, y_nonlin, label='Nonlinear')

plt.legend()
plt.grid()
plt.title("Comparison: Linear vs Quadratic vs Nonlinear")
plt.show()


print("Linear Coeff:", coef_lin)
print("Quadratic Coeff:", coef_quad)
print("Nonlinear Coeff:", coef_nonlin)