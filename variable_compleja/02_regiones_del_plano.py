"""Seis regiones del plano complejo: cuáles son abiertas y cuáles conexas."""

import numpy as np
import matplotlib.pyplot as plt

# Configuración general
fig, axs = plt.subplots(2, 3, figsize=(15, 10))
axs = axs.flatten()

# (a) |z - (2 - i)| <= 1
center = 2 - 1j
radius = 1
theta = np.linspace(0, 2*np.pi, 100)
x = center.real + radius * np.cos(theta)
y = center.imag + radius * np.sin(theta)
axs[0].fill(x, y, alpha=0.5, color='blue')
axs[0].plot(x, y, color='black')
axs[0].set_title('(a) |z - (2-i)| <= 1\nNo abierto, conexo')
axs[0].set_xlabel('Re')
axs[0].set_ylabel('Im')
axs[0].grid(True)
axs[0].axis('equal')

# (b) |2z + 3| > 3 -> |z + 1.5| > 1.5
center_b = -1.5
radius_b = 1.5
# Dibujar el exterior del disco: usamos un grande bounding box
x_b = np.linspace(-5, 5, 400)
y_b = np.linspace(-5, 5, 400)
X_b, Y_b = np.meshgrid(x_b, y_b)
Z_b = X_b + 1j*Y_b
condition_b = np.abs(Z_b + 1.5) > 1.5
axs[1].contourf(X_b, Y_b, condition_b, levels=[0.5, 1.5], colors=['lightgreen'], alpha=0.5)
circle_b = plt.Circle((-1.5, 0), 1.5, color='black', fill=False)
axs[1].add_patch(circle_b)
axs[1].set_title('(b) |2z+3|>3\nAbierto, conexo (dominio)')
axs[1].set_xlabel('Re')
axs[1].set_ylabel('Im')
axs[1].grid(True)
axs[1].axis('equal')

# (c) Im z > 1
x_c = np.linspace(-5, 5, 400)
y_c = np.linspace(-5, 5, 400)
X_c, Y_c = np.meshgrid(x_c, y_c)
condition_c = Y_c > 1
axs[2].contourf(X_c, Y_c, condition_c, levels=[0.5, 1.5], colors=['lightcoral'], alpha=0.5)
axs[2].axhline(y=1, color='black', linestyle='--')
axs[2].set_title('(c) Im z > 1\nAbierto, conexo (dominio)')
axs[2].set_xlabel('Re')
axs[2].set_ylabel('Im')
axs[2].grid(True)
axs[2].axis('equal')

# (d) Im z = 1
x_d = np.linspace(-5, 5, 100)
y_d = np.ones_like(x_d)
axs[3].plot(x_d, y_d, color='purple', linewidth=2)
axs[3].set_title('(d) Im z = 1\nNo abierto, conexo')
axs[3].set_xlabel('Re')
axs[3].set_ylabel('Im')
axs[3].grid(True)
axs[3].axis('equal')

# (e) 0 <= arg z <= pi/4 (z != 0)
theta_e = np.linspace(0, np.pi/4, 100)
# La región es solo la cuña entre los dos rayos, no todo el cuadrante
axs[4].fill(np.append(0, 5*np.cos(theta_e)), np.append(0, 5*np.sin(theta_e)), color='orange', alpha=0.3)
axs[4].plot([0, 5*np.cos(0)], [0, 5*np.sin(0)], color='black')
axs[4].plot([0, 5*np.cos(np.pi/4)], [0, 5*np.sin(np.pi/4)], color='black')
axs[4].set_title('(e) 0 <= arg z <= pi/4\nNo abierto, conexo')
axs[4].set_xlabel('Re')
axs[4].set_ylabel('Im')
axs[4].grid(True)
axs[4].axis('equal')

# (f) |z-4| >= |z| -> x <= 2
x_f = np.linspace(-5, 5, 400)
y_f = np.linspace(-5, 5, 400)
X_f, Y_f = np.meshgrid(x_f, y_f)
Z_f = X_f + 1j*Y_f
condition_f = np.abs(Z_f - 4) >= np.abs(Z_f)
axs[5].contourf(X_f, Y_f, condition_f, levels=[0.5, 1.5], colors='lightblue', alpha=0.5)
axs[5].axvline(x=2, color='black', linestyle='--')
axs[5].set_title('(f) |z-4| >= |z|\nNo abierto, conexo')
axs[5].set_xlabel('Re')
axs[5].set_ylabel('Im')
axs[5].grid(True)
axs[5].axis('equal')

plt.tight_layout()
plt.show()
