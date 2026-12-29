"""Campo en el eje de un par de bobinas de Helmholtz."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
mu0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío (H/m)
N = 100  # Número de vueltas (ejemplo)
I = 1.0  # Corriente (A)
b = 1.0  # Radio de las bobinas (m)
d = b  # Separación para Helmholtz

# Función para el campo de una bobina
def B_single(z, b, N, I):
    return (mu0 * N * I * b**2) / (2 * (b**2 + z**2)**(3/2))

# Función para el campo total de ambas bobinas
def B_total(x, b, d, N, I):
    z_left = x + d/2  # Distancia a la bobina izquierda
    z_right = x - d/2  # Distancia a la bobina derecha
    B_left = B_single(z_left, b, N, I)
    B_right = B_single(z_right, b, N, I)
    return B_left + B_right

# Rango de x en el eje
x_vals = np.linspace(-b, b, 400)
B_vals = B_total(x_vals, b, d, N, I)

# Gráfica
plt.figure(figsize=(8, 6))
plt.plot(x_vals, B_vals, label='$B(x)$', color='blue')
plt.axvline(x=-d/2, color='red', linestyle='--', label='Posición de las bobinas')
plt.axvline(x=d/2, color='red', linestyle='--')
plt.xlabel('Posición en el eje $x$ (m)')
plt.ylabel('Campo magnético $B$ (T)')
plt.title('Campo magnético en el eje para bobinas de Helmholtz ($d = b$)')
plt.grid(True)
plt.legend()
plt.show()
