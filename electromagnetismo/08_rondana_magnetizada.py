"""Campo en el eje de una rondana delgada magnetizada."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
mu0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío (H/m)
M0 = 1e3  # Magnetización (A/m)
l = 0.01  # Grosor (m)
a = 0.1   # Radio interior (m)
b = 0.2   # Radio exterior (m)

# Función para B_z
def B_z(z, a, b, M0, l):
    term1 = b**2 / (z**2 + b**2)**(3/2)
    term2 = a**2 / (z**2 + a**2)**(3/2)
    return (mu0 * M0 * l / 2) * (term1 - term2)

# Rango de z
z_vals = np.linspace(-0.5, 0.5, 1000)  # Desde -0.5 m a 0.5 m
B_vals = B_z(z_vals, a, b, M0, l)

# Gráfica
plt.figure(figsize=(8, 6))
plt.plot(z_vals, B_vals, label='$B_z(z)$', color='blue')
plt.axvline(x=0, color='gray', linestyle='--', label='$z=0$')
plt.xlabel('$z$ (m)')
plt.ylabel('$B_z$ (T)')
plt.title('Campo magnético en el eje $z$ para una rondana magnetizada')
plt.grid(True)
plt.legend()
plt.show()
