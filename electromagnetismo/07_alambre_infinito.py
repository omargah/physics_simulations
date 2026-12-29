"""Líneas de campo de un alambre infinito."""

import numpy as np
import matplotlib.pyplot as plt

# Constantes
mu_0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío
I = 1.0  # Corriente en el alambre (Amperios)

# Definir el campo magnético de un alambre infinito en el eje z
def magnetic_field_infinite_wire(x, y, I):
    """
    Calcula el campo magnético (B) de un alambre infinito en el eje z.
    B = (mu_0 * I / (2 * pi * r)) * (-y/r, x/r)
    """
    r_sq = x**2 + y**2
    r = np.sqrt(r_sq)
    # Evitar división por cero en el alambre
    r[r == 0] = np.finfo(float).eps

    B_x = mu_0 * I / (2 * np.pi * r_sq) * (-y)
    B_y = mu_0 * I / (2 * np.pi * r_sq) * (x)
    return B_x, B_y

# Crear una cuadrícula de puntos en el plano xy
x_vals = np.linspace(-1, 1, 30)
y_vals = np.linspace(-1, 1, 30)
X, Y = np.meshgrid(x_vals, y_vals)

# Calcular el campo magnético en cada punto de la cuadrícula
B_x, B_y = magnetic_field_infinite_wire(X, Y, I)
B_magnitude = np.sqrt(B_x**2 + B_y**2)

# Crear el gráfico
fig, ax = plt.subplots(figsize=(8, 8))

# Dibujar las líneas de campo con streamplot
ax.streamplot(X, Y, B_x, B_y, color=B_magnitude, cmap='plasma', density=2, linewidth=1, arrowsize=1.5)

# Añadir un círculo para representar el alambre
ax.plot(0, 0, 'o', color='red', markersize=8, label='Alambre (Eje z)')

# Configurar el gráfico
ax.set_title('Campo Magnético de un Alambre Infinito (Sección Transversal)', fontsize=16)
ax.set_xlabel('Coordenada x', fontsize=12)
ax.set_ylabel('Coordenada y', fontsize=12)
ax.set_aspect('equal', adjustable='box')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

plt.show()
