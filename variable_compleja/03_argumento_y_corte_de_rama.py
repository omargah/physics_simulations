"""Argumento principal de z y su corte de rama."""

import numpy as np
import matplotlib.pyplot as plt

# Crear una cuadrícula de puntos en el plano complejo
x = np.linspace(-2, 2, 400)
y = np.linspace(-2, 2, 400)
X, Y = np.meshgrid(x, y)
Z = X + 1j * Y

# Graficar el mapeo, usando un mapa de calor para el argumento
fig, ax = plt.subplots(figsize=(8, 8))
ax.pcolormesh(X, Y, np.angle(Z), cmap='hsv', shading='auto')
ax.set_title('Visualización del Argumento de z en el Plano Complejo')
ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')
ax.axhline(0, color='k', linestyle='--', linewidth=1)
ax.axvline(0, color='k', linestyle='--', linewidth=1)
ax.set_aspect('equal', adjustable='box')

plt.show()
