"""Potencial vectorial de un cable finito: expresión exacta contra aproximada."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
mu0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío (H/m)
I = 1.0  # Corriente (A)
L = 1.0  # Semilongitud del cable (m)

# Función exacta de A_z
def A_z_exact(r_c, L, I):
    return (mu0 * I / (2 * np.pi)) * np.log((L + np.sqrt(r_c**2 + L**2)) / r_c)

# Función aproximada de A_z
def A_z_approx(r_c, L, I):
    return (mu0 * I / (2 * np.pi)) * np.log(2 * L / r_c)

# Rango de r_c
r_c_vals = np.linspace(0.001, 0.1, 100)  # r_c desde 1 mm hasta 10 cm

# Calculamos A_z
A_exact = A_z_exact(r_c_vals, L, I)
A_approx = A_z_approx(r_c_vals, L, I)

# Gráfica
plt.figure(figsize=(8, 6))
plt.plot(r_c_vals, A_exact, label='Exacta', color='blue')
plt.plot(r_c_vals, A_approx, label='Aproximada', color='red', linestyle='--')
plt.xlabel('$r_c$ (m)')
plt.ylabel('$A_z$ (T·m)')
plt.title('Potencial vectorial $A_z$ para cable de longitud $2L$')
plt.legend()
plt.grid(True)
plt.show()
