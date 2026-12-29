"""Corre todos los programas y guarda sus gráficas en figuras/ sin abrir ventanas."""

import runpy
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).parent
SALIDA = RAIZ / "figuras"
SALIDA.mkdir(exist_ok=True)

for programa in sorted(RAIZ.glob("*/[0-9][0-9]_*.py")):
    plt.close("all")
    # Sin plt.show() de por medio, las figuras quedan abiertas y se guardan aquí
    plt.show = lambda *args, **kwargs: None
    runpy.run_path(str(programa))
    for i, numero in enumerate(plt.get_fignums(), start=1):
        nombre = f"{programa.parent.name}_{programa.stem}_{i}.png"
        plt.figure(numero).savefig(SALIDA / nombre, dpi=90, bbox_inches="tight")
        print(nombre)
