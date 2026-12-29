"""El gradiente de r es el vector unitario radial."""

import numpy as np
import matplotlib.pyplot as plt

# --- Configuración del Gráfico ---
# Crear una malla de puntos (x, y) donde evaluaremos el campo vectorial
x, y = np.meshgrid(np.linspace(-10, 10, 15),
                   np.linspace(-10, 10, 15))

# Calcular la magnitud r en cada punto de la malla
# Se añade un valor muy pequeño (epsilon) para evitar la división por cero en el origen
epsilon = 1e-9
r = np.sqrt(x**2 + y**2) + epsilon

# --- Cálculo de los Componentes del Campo Vectorial ---
# El resultado de la identidad es ∇r = r_vector / r = (x/r, y/r)
# Estos son los componentes u (horizontal) y v (vertical) del vector unitario r_hat
u = x / r
v = y / r

# --- Creación del Gráfico ---
plt.figure(figsize=(10, 10))
ax = plt.gca()

# Dibujar los vectores (flechas) en la malla
# El comando 'quiver' es específico para campos vectoriales
quiver_plot = plt.quiver(x, y, u, v, color='dodgerblue',
                         angles='xy', scale_units='xy', scale=1.5)

# Añadir una leyenda para un vector de referencia
plt.quiverkey(quiver_plot, X=0.85, Y=1.05, U=1,
              label='Vector Unitario (Magnitud=1)', labelpos='E')


# --- Estilo y Títulos ---
# Establecer los límites y la relación de aspecto para que sea un círculo perfecto
ax.set_aspect('equal', adjustable='box')
plt.xlim(-12, 12)
plt.ylim(-12, 12)
plt.grid(True, linestyle='--', alpha=0.6)

# Títulos y etiquetas
plt.title('Visualización del Campo Vectorial: $ \\nabla r = \\frac{\\vec{r}}{r} = \\hat{r} $', fontsize=16)
plt.xlabel('$x$', fontsize=14)
plt.ylabel('$y$', fontsize=14)
plt.suptitle('Teoría Electromagnética I - UAM Iztapalapa', fontsize=10, y=0.92)

# Mostrar el gráfico
plt.show()
