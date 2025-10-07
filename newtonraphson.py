import math

# ========================================
# FUNGSI SISTEM
# ========================================
def f1(x, y):
    """Fungsi pertama: f1(x,y) = x^2 + xy - 10"""
    return x**2 + x*y - 10

def f2(x, y):
    """Fungsi kedua: f2(x,y) = y + 3xy^2 - 57"""
    return y + 3*x*y**2 - 57

# ========================================
# METODE NEWTON-RAPHSON
# ========================================
def newton_raphson_2var(x0=1.5, y0=3.5, tol=1e-6, max_iter=100):
    x, y = x0, y0
    print("Iter |      x        |      y        |    Δx        |    Δy")
    print("-------------------------------------------------------------")

    for i in range(1, max_iter + 1):
        # Hitung fungsi
        F1 = f1(x, y)
        F2 = f2(x, y)

        # Jacobian
        J11 = 2*x + y
        J12 = x
        J21 = 3*y**2
        J22 = 1 + 6*x*y

        # Determinan Jacobian
        detJ = J11*J22 - J12*J21
        if detJ == 0:
            print(f"Iterasi ke-{i}: Jacobian singular, metode gagal.")
            return

        # Update menggunakan invers Jacobian manual
        dx = (-F1*J22 + F2*J12) / detJ
        dy = (-J11*F2 + F1*J21) / detJ

        x_new = x + dx
        y_new = y + dy

        print(f"{i:3d} | {x_new:11.6f} | {y_new:11.6f} | {abs(dx):10.6f} | {abs(dy):10.6f}")

        if max(abs(dx), abs(dy)) < tol:
            print(f"\nKonvergen pada iterasi {i}: x = {x_new:.6f}, y = {y_new:.6f}")
            return x_new, y_new

        x, y = x_new, y_new

    print("\nTidak konvergen sampai iterasi maksimum.")

# ========================================
# PEMANGGILAN
# ========================================
if __name__ == "__main__":
    newton_raphson_2var()
