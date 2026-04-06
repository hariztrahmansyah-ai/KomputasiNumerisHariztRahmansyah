import math

def f(x):
    return x - math.cos(x)

x0 = 0.6
x1 = 0.8

def secant(x0, x1, tol=1e-13, max_iter=100):
    print(f"{'Iter':<5} {'x0':<20} {'x1':<20} {'x2':<20} {'f(x2)':<20}")

    for i in range(1, max_iter + 1):
        f0 = f(x0)
        f1 = f(x1)

        if (f1 - f0) == 0:
            print("Pembagi nol, metode gagal.")
            return None

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        f2 = f(x2)

        print(f"{i:<5} {x0:<20.15f} {x1:<20.15f} {x2:<20.15f} {f2:<20.15e}")

        if abs(x2 - x1) < tol:
            print("\nAkar ditemukan:")
            print(f"x = {x2:.15f}")
            print(f"Jumlah iterasi = {i}")
            return x2

        x0 = x1
        x1 = x2

    print("Tidak konvergen")
    return None


root = secant(x0, x1)