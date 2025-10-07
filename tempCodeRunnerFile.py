import math

# ========================================
# FUNGSI ITERASI
# ========================================
def g1A(x, y):
    """Fungsi iterasi untuk x"""
    return (10 - x**2) / y

def g2B(x, y_old):
    """Fungsi iterasi untuk y dengan pengecekan akar negatif"""
    val = (57 - y_old) / (3 * x)
    if val < 0:
        raise ValueError("Nilai di dalam akar negatif!")
    return math.sqrt(val)

# ========================================
# METODE GAUSS-SEIDEL
# ========================================
def gauss_seidel_safe(x0=1.5, y0=3.5, tol=1e-6, max_iter=100):
    x, y = x0, y0
    print("Iter |      x        |      y        |    Δx        |    Δy")
    print("-------------------------------------------------------------")

    for i in range(1, max_iter + 1):
        try:
            x_new = g1A(x, y)       # update x menggunakan y lama
            y_new = g2B(x_new, y)   # update y menggunakan x baru
        except ValueError as e:
            print(f"Iterasi ke-{i}: Error matematis ({e})")
            return

        dx = abs(x_new - x)
        dy = abs(y_new - y)

        print(f"{i:3d} | {x_new:11.6f} | {y_new:11.6f} | {dx:10.6f} | {dy:10.6f}")

        if max(dx, dy) < tol:
            print(f"\nKonvergen pada iterasi {i}: x = {x_new:.6f}, y = {y_new:.6f}")
            return x_new, y_new

        # update untuk iterasi berikutnya
        x, y = x_new, y_new

    print("\nTidak konvergen sampai iterasi maksimum.")

# ========================================
# PEMANGGILAN
# ========================================
if __name__ == "__main__":
    gauss_seidel_safe()
