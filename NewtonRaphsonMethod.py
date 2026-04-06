import math

def f(x):
    return x - math.cos(x)

x0 = 0.8

def df(x):
    return 1 + math.sin(x)

def newton_raphson(x0, tol=1e-13, max_iter=100):
    print(f"{'Iter':<5} {'x':<30} {'f(x)':<30}")

    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)

        if dfx == 0:
            print("Turunan nol, metode gagal.")
            return None

        x_new = x - fx / dfx

        print(f"{i:<5} {x:<30.15f} {fx:<30.15e}")

        if abs(x_new - x) < tol:
            print("\nAkar ditemukan:")
            print(f"x = {x_new:.15f}")
            print(f"Jumlah iterasi = {i}")
            return x_new

        x = x_new

    print("Tidak konvergen")
    return None


root = newton_raphson(x0)