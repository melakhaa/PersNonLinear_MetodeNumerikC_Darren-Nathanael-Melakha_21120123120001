import numpy as np

def F(x, y):
    """Sistem persamaan non-linear"""
    return np.array([
        x**2 + x*y - 10,
        3*x*y**2 + y - 57
    ])

def secant_method_alt(tol=1e-6, max_iter=100):
    # Tebakan awal
    x_prev, y_prev = 1.5, 3.5
    x_curr, y_curr = 2.0, 4.0

    print("Iter |        x        |        y        |      Δx        |      Δy")
    print("-------------------------------------------------------------------")

    step = 1
    converged = False

    while step <= max_iter and not converged:
        F_prev = F(x_prev, y_prev)
        F_curr = F(x_curr, y_curr)

        try:
            # Update Secant per variabel
            dx = (x_curr - x_prev) / (F_curr[0] - F_prev[0]) * (-F_curr[0])
            dy = (y_curr - y_prev) / (F_curr[1] - F_prev[1]) * (-F_curr[1])
        except ZeroDivisionError:
            print(f"Iterasi ke-{step}: Pembagian dengan nol!")
            break

        x_next = x_curr + dx
        y_next = y_curr + dy

        print(f"{step:3d} | {x_next:13.8f} | {y_next:13.8f} | {dx:12.8f} | {dy:12.8f}")

        if max(abs(dx), abs(dy)) < tol:
            converged = True
            print(f"\nKonvergen pada iterasi ke-{step}: x = {x_next:.6f}, y = {y_next:.6f}")
            break

        # Update titik untuk iterasi berikutnya
        x_prev, y_prev = x_curr, y_curr
        x_curr, y_curr = x_next, y_next
        step += 1

    if not converged:
        print("\nTidak konvergen sampai iterasi maksimum.")

# ========================================
# PEMANGGILAN
# ========================================
if __name__ == "__main__":
    secant_method_alt()
