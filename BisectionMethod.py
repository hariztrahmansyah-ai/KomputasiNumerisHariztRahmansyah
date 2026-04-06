import math

def f(x):
    return x - math.cos(x)

a = 0.6
b = 0.8

def Bisection(a, b, tol=1e-13, max_iter=1000):
    if f(a) * f(b) >= 0:
        print("Interval tidak valid.")
        return None

    print(f"{'Iter':<5} {'a':<30} {'b':<30} {'c':<30} {'f(c)':<30}")

    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)

        print(f"{i:<5} {a:<30.15f} {b:<30.15f} {c:<30.15f} {fc:<30.15e}")

        if abs(fc) < tol or (b - a) / 2 < tol:
            print("\nAkar ditemukan:")
            print(f"x = {c:.15f}")
            print(f"Jumlah iterasi = {i}")
            return c
        
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    print("Tidak konvergen dalam iterasi maksimum")
    return None

root = Bisection(a, b)