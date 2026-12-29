"""Fórmula de Euler y potencias de un número complejo unitario (De Moivre)."""

import numpy as np
import matplotlib.pyplot as plt

# 1. Gráfico del Círculo Unitario y e^(iθ)
plt.figure(figsize=(12, 5))

# Primer subplot: Círculo Unitario y un ángulo ejemplo
plt.subplot(1, 2, 1)
theta = np.pi / 3  # 60 grados, como ejemplo

# Círculo unitario
circle_x = np.cos(np.linspace(0, 2*np.pi, 100))
circle_y = np.sin(np.linspace(0, 2*np.pi, 100))
plt.plot(circle_x, circle_y, 'b-', label='Círculo Unitario ($|z|=1$)')

# Vector e^(iθ)
x_val = np.cos(theta)
y_val = np.sin(theta)
plt.arrow(0, 0, x_val, y_val, head_width=0.05, head_length=0.05, fc='r', ec='r', label=f'$e^{{i\\theta}}$, $\\theta = {theta/np.pi:.2f}\\pi$')

# Ejes y estilo
plt.axhline(y=0, color='k', linestyle='--', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='--', alpha=0.3)
plt.xlabel('Parte Real')
plt.ylabel('Parte Imaginaria')
plt.title('Representación de $e^{i\\theta}$ en el Plano Complejo')
plt.axis('equal')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# 2. Segundo subplot: Visualización de la Fórmula de De Moivre
plt.subplot(1, 2, 2)
n = 5  # Potencia a calcular
theta = np.pi / 6 # 30 grados, otro ejemplo
z = np.cos(theta) + 1j * np.sin(theta)

# Punto original z
plt.plot(np.real(z), np.imag(z), 'ro', markersize=8, label=f'$z = e^{{i({theta/np.pi:.2f}\\pi)}}$')

# Puntos z^n para k=1 hasta n
for k in range(1, n+1):
    z_k = z**k
    angle_k = k * theta
    plt.arrow(0, 0, np.real(z_k), np.imag(z_k), head_width=0.05, head_length=0.05, fc='green', ec='green', alpha=0.7)
    plt.plot(np.real(z_k), np.imag(z_k), 'go', markersize=6, label=f'$z^{{{k}}} = e^{{i({angle_k/np.pi:.2f}\\pi)}}$' if k < 4 else "")

# Círculo unitario de referencia
plt.plot(circle_x, circle_y, 'b-', alpha=0.5)

# Ejes y estilo
plt.axhline(y=0, color='k', linestyle='--', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='--', alpha=0.3)
plt.xlabel('Parte Real')
plt.ylabel('Parte Imaginaria')
plt.title(f'Fórmula de De Moivre: $(e^{{i\\theta}})^{n} = e^{{i{n}\\theta}}$')
plt.axis('equal')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(loc='upper left', bbox_to_anchor=(1, 1))

plt.tight_layout()
plt.show()
