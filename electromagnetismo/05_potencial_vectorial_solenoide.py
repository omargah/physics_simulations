"""Potencial vectorial y campo de un solenoide ideal."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
mu0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío (H/m)
n = 1000  # Vueltas por metro (ejemplo)
I = 1.0  # Corriente (A)
a = 0.1  # Radio del solenoide (m)

# Función para A_phi
def A_phi(s):
    # Handle s=0 case to avoid division by zero
    s = np.where(s == 0, 1e-10, s)
    return np.where(s < a, (mu0 * n * I * s) / 2, (mu0 * n * I * a**2) / (2 * s))

# Función para B_z
def B_z(s):
    return np.where(s < a, mu0 * n * I, 0)

# Rango de s
s_vals = np.linspace(0, 2*a, 1000)

# Gráficas
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
# Use raw strings for labels to avoid SyntaxWarning
plt.plot(s_vals, A_phi(s_vals), label=r'$A_\phi(s)$', color='blue')
plt.axvline(x=a, color='red', linestyle='--', label='$s = a$')
plt.xlabel('$s$ (m)')
plt.ylabel(r'$A_\phi$ (T·m)')
plt.title(r'Potencial vectorial $A_\phi$')
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(s_vals, B_z(s_vals), label='$B_z(s)$', color='green')
plt.axvline(x=a, color='red', linestyle='--', label='$s = a$')
plt.xlabel('$s$ (m)')
plt.ylabel('$B_z$ (T)')
plt.title('Campo magnético $B_z$')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
