"""Campo vectorial (u, -v) asociado a f(z) = z²."""

import numpy as np
import matplotlib.pyplot as plt

# Crear una malla de puntos en el plano complejo
x, y = np.meshgrid(np.linspace(-2, 2, 20), np.linspace(-2, 2, 20))

# Componentes del campo F1 = (u, -v)
u = x**2 - y**2
v = 2*x*y

# Graficar el campo vectorial (circulación)
plt.figure(figsize=(8, 8))
plt.quiver(x, y, u, -v, color='b')
plt.title('Campo Vectorial F = (u, -v) para f(z) = z^2')
plt.xlabel('Re(z)')
plt.ylabel('Im(z)')
plt.grid()
plt.show()
