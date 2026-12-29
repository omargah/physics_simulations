"""Campo B = C s² φ̂, su rotacional y la superficie para el teorema de Stokes."""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
C = 1.0  # Constante (T/m²)
R = 1.0  # Radio de la espira (m)

# 1. Diagrama del campo magnético y espira
s = np.linspace(0.1, 2, 10)  # Evitar s=0 por división
phi = np.linspace(0, 2*np.pi, 20)
s_grid, phi_grid = np.meshgrid(s, phi)

# Convertir a cartesianas para visualización
x = s_grid * np.cos(phi_grid)
y = s_grid * np.sin(phi_grid)

# Componentes de B (cilíndricas a cartesianas)
B_phi = C * s_grid**2
Bx = -B_phi * np.sin(phi_grid)  # B_x = -B_ϕ sin(ϕ)
By = B_phi * np.cos(phi_grid)   # B_y = B_ϕ cos(ϕ)

plt.figure(figsize=(10, 8))
plt.quiver(x, y, Bx, By, color='blue', scale=30, label='$\\mathbf{B}$')
circle = plt.Circle((0, 0), R, color='red', fill=False, linewidth=2, label='Espira')
plt.gca().add_patch(circle)
plt.title('Campo magnético $\\mathbf{B} = C s^2 \\hat{\\phi}$ y espira circular')
plt.xlabel('$x$ (m)')
plt.ylabel('$y$ (m)')
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()

# 2. Rotacional de B (∇ × B = 3C s ẑ) y superficie para Stokes
x_disk = np.linspace(-R, R, 50)
y_disk = np.linspace(-R, R, 50)
X_disk, Y_disk = np.meshgrid(x_disk, y_disk)
s_disk = np.sqrt(X_disk**2 + Y_disk**2)
curl_z = 3 * C * s_disk  # (∇ × B)_z

# Máscara fuera del disco
curl_z[s_disk > R] = np.nan

plt.figure(figsize=(10, 8))
contour = plt.contourf(X_disk, Y_disk, curl_z, cmap='viridis', alpha=0.7)
plt.colorbar(contour, label='$(\\nabla \\times \\mathbf{B})_z$ (T/m)')
plt.contour(X_disk, Y_disk, curl_z, colors='k', linewidths=0.5)
circle_disk = plt.Circle((0, 0), R, color='red', fill=False, linewidth=2, label='Espira')
plt.gca().add_patch(circle_disk)
plt.title('Rotacional $\\nabla \\times \\mathbf{B}$ y superficie de integración')
plt.xlabel('$x$ (m)')
plt.ylabel('$y$ (m)')
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()
