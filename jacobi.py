import math

# ========================================
# FUNGSI ITERASI JACOBI
# ========================================
def g_x(x, y):
    """Hitung nilai x berikutnya"""
    return (10 - x**2) / y

def g_y(x, y_prev):
    """Hitung nilai y berikutnya dengan pengecekan akar negatif"""
    val = (57 - y_prev) / (3 * x)
    if val < 0:
        raise ValueError("Akar negatif tidak diperbolehkan!")
    return math.sqrt(val)

# ========================================
# METODE JACOBI DENGAN WHILE LOOP
# ========================================
def jacobi_while(x_start=1.5, y_start=3.5, tol=1e-6, max_iter=100):
    x, y = x_start, y_start
    step = 1
    converged = False

    print("Iter |      x        |      y        |   Δx       |   Δy")
    print("---------------------------------------------------------")

    while step <= max_iter and not converged:
        try:
            x_next = g_x(x, y)  # x baru dari y lama
            y_next = g_y(x, y)  # y baru dari nilai lama
        except ValueError as e:
            print(f"Step {step}: Error matematis ({e})")
            return

        delta_x = abs(x_next - x)
        delta_y = abs(y_next - y)

        print(f"{step:3d} | {x_next:11.6f} | {y_next:11.6f} | {delta_x:10.6f} | {delta_y:10.6f}")

        if max(delta_x, delta_y) < tol:
            converged = True
            print(f"\nKonvergen pada step {step}: x = {x_next:.6f}, y = {y_next:.6f}")
            return x_next, y_next

        x, y = x_next, y_next
        step += 1

    if not converged:
        print("\nTidak konvergen dalam jumlah iterasi maksimum.")

# ========================================
# PEMANGGILAN
# ========================================
if __name__ == "__main__":
    jacobi_while()
