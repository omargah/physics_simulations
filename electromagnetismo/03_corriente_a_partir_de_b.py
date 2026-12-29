"""Densidad de corriente J que produce un campo B = (k/s) ẑ."""

import numpy as np
import matplotlib.pyplot as plt

# Constantes
k = 1.0  # Constante arbitraria en T·m
mu0 = 4 * np.pi * 1e-7  # Permeabilidad del vacío en H/m

# 1. Gráficas de magnitud de B y J en función de s
s_vals = np.linspace(0.1, 2, 100)  # Rango de s desde 0.1 m hasta 2 m
B_z = k / s_vals  # Campo magnético B_z = k/s
J_phi = k / (mu0 * s_vals**2)  # Densidad de corriente J_phi = k/(μ0 s²)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(s_vals, B_z, label='$B_z(s)$', color='blue')
plt.xlabel('$s$ (m)')
plt.ylabel('$B_z$ (T)')
plt.title('Campo magnético $B_z$')
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(s_vals, J_phi, label=r'$J_\phi(s)$', color='red')
plt.xlabel('$s$ (m)')
plt.ylabel(r'$J_\phi$ (A/m²)')
plt.title(r'Densidad de corriente $J_\phi$')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

# 2. Visualización vectorial de J en el plano xy
x = np.linspace(-2, 2, 20)  # Grid en x de -2 m a 2 m
y = np.linspace(-2, 2, 20)  # Grid en y de -2 m a 2 m
X, Y = np.meshgrid(x, y)
s = np.sqrt(X**2 + Y**2)
s[s == 0] = 1e-10  # Evitar división por cero

# Componentes cartesianas de J
J_x = - (k * Y) / (mu0 * s**3)
J_y = (k * X) / (mu0 * s**3)

plt.figure(figsize=(8, 8))
plt.quiver(X, Y, J_x, J_y, scale=1e7, color='red')  # Scale ajustado para visualización
plt.xlabel('x (m)')
plt.ylabel('y (m)')
plt.title(r'Densidad de corriente $\mathbf{J}$ en el plano xy')
plt.grid(True)
plt.axis('equal')
plt.show()

# 3. Visualización con streamplot de J
plt.figure(figsize=(8, 8))
plt.streamplot(X, Y, J_x, J_y, color='red', density=2)
plt.xlabel('x (m)')
plt.ylabel('y (m)')
plt.title(r'Líneas de corriente de $\mathbf{J}$')
plt.grid(True)
plt.axis('equal')
plt.show()

# 4. Gráfica de contorno de B_z en el plano xy
B_z_grid = k / s  # B_z en el grid

plt.figure(figsize=(8, 8))
contour = plt.contourf(X, Y, B_z_grid, levels=50, cmap='viridis')
plt.colorbar(contour, label='$B_z$ (T)')
plt.xlabel('x (m)')
plt.ylabel('y (m)')
plt.title('Campo magnético $B_z$ en el plano xy')
plt.axis('equal')
plt.show()
