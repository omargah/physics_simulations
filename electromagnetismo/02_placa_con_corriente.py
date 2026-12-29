"""Campo magnético de una placa gruesa con densidad de corriente uniforme."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
a = 1.0  # metros
J = 1.0  # A/m²
mu0 = 4 * np.pi * 1e-7  # H/m

# Función para B_y
def B_y(z):
    if z > a:
        return -mu0 * J * a
    elif z < -a:
        return mu0 * J * a
    else:
        return -mu0 * J * z

# Vector de z
z_vals = np.linspace(-2*a, 2*a, 1000)
B_vals = [B_y(z) for z in z_vals]

# Gráfica
plt.figure(figsize=(8, 6))
plt.plot(z_vals, B_vals, label='$B_y(z)$', color='b')
plt.axvline(x=a, color='r', linestyle='--', label='$z = a$')
plt.axvline(x=-a, color='r', linestyle='--', label='$z = -a$')
plt.xlabel('$z$ (m)')
plt.ylabel('$B_y$ (T)')
plt.title('Campo magnético $\\mathbf{B} = B_y \\hat{\\mathbf{y}}$ en función de $z$')
plt.grid(True)
plt.legend()
plt.show()
