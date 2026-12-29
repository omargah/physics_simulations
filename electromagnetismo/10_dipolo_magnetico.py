"""Dirección del campo de un dipolo magnético."""

import numpy as np
import matplotlib.pyplot as plt

# Definición del momento dipolar magnético m
m = np.array([0.0, 0.0, 1.0])

# Generar una malla de puntos en el plano x-z
nx, nz = 50, 50
x_range = np.linspace(-1.5, 1.5, nx)
z_range = np.linspace(-1.5, 1.5, nz)
X, Z = np.meshgrid(x_range, z_range)

# Calcular las componentes del campo B para cada punto
Bx = np.zeros((nx, nz))
Bz = np.zeros((nx, nz))
for i in range(nx):
    for j in range(nz):
        r = np.array([X[i, j], 0.0, Z[i, j]])
        r_mag = np.linalg.norm(r)

        # Fórmula del campo dipolar magnético: B = (mu0 / 4pi) * (3(m.r)r - m*r^2) / r^5
        if r_mag > 1e-6: # Evitar la singularidad en el origen
            B_vector = (3.0 * np.dot(m, r) * r - m * r_mag**2) / r_mag**5
            Bx[i, j] = B_vector[0] # Assign the x-component
            Bz[i, j] = B_vector[2] # Assign the z-component

# Normalizar los vectores para la visualización
norm = np.sqrt(Bx**2 + Bz**2)
Bx[norm!= 0] /= norm[norm!= 0]
Bz[norm!= 0] /= norm[norm!= 0]

# Crear el gráfico
fig, ax = plt.subplots(figsize=(8, 8))
ax.quiver(X, Z, Bx, Bz, color='b', scale=30, headwidth=5, headlength=7)
ax.set_title('Visualización del Campo Magnético de un Dipolo')
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Z')
ax.set_aspect('equal')
plt.show()
