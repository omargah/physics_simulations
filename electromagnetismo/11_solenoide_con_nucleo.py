"""Campo B de un solenoide sin núcleo y con un núcleo magnetizado.

El solenoide se arma con espiras circulares. El núcleo se modela como un imán
permanente con polarización fija: es una aproximación, no calcula cómo
responde un material ferromagnético real.
"""

import magpylib as mp
import numpy as np
import matplotlib.pyplot as plt

# Solenoide: 40 espiras de 0.5 m de radio repartidas en 2 m sobre el eje z
solenoide = mp.Collection([
    mp.current.Circle(current=1000.0, diameter=1.0, position=(0, 0, z))
    for z in np.linspace(-1, 1, 40)
])

# Núcleo: cilindro con polarización a lo largo del eje z (en teslas)
nucleo = mp.magnet.Cylinder(polarization=(0, 0, 0.1), dimension=(0.8, 2.0))

# Puntos de observación en el plano x-z
x = np.linspace(-2, 2, 60)
z = np.linspace(-2, 2, 60)
X, Z = np.meshgrid(x, z)
puntos = np.stack([X, np.zeros_like(X), Z], axis=-1)

B_vacio = solenoide.getB(puntos)
B_nucleo = B_vacio + nucleo.getB(puntos)

fig, ejes = plt.subplots(1, 2, figsize=(12, 6))
for ax, B, titulo in zip(ejes, (B_vacio, B_nucleo),
                         ('Solenoide sin núcleo', 'Solenoide con núcleo magnetizado')):
    ax.streamplot(x, z, B[..., 0], B[..., 2], density=1.6, linewidth=0.9)
    ax.set_title(titulo)
    ax.set_xlabel('x (m)')
    ax.set_ylabel('z (m)')
    ax.set_aspect('equal')
plt.tight_layout()
plt.show()
