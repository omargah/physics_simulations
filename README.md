# Simulaciones de física en Python

Gráficas y cálculos cortos que acompañan mis cursos de la Licenciatura en Física (UAM Iztapalapa): electromagnetismo, variable compleja y física estadística.

*Short Python programs that visualize electromagnetism, complex analysis and quantum statistics, written for my physics degree.*

| Bobinas de Helmholtz | Alambre infinito |
|---|---|
| ![Campo en el eje de las bobinas de Helmholtz](figuras/electromagnetismo_04_bobinas_de_helmholtz_1.png) | ![Líneas de campo de un alambre infinito](figuras/electromagnetismo_07_alambre_infinito_1.png) |

![Ocupación de Fermi-Dirac y de Bose-Einstein](figuras/fermi_bose.png)

## Contenido

**[Electromagnetismo](electromagnetismo/)**

| Programa | Qué muestra |
|---|---|
| [01](electromagnetismo/01_circulacion_y_stokes.py) | Circulación, rotacional y teorema de Stokes |
| [02](electromagnetismo/02_placa_con_corriente.py) | Campo de una placa gruesa con corriente uniforme |
| [03](electromagnetismo/03_corriente_a_partir_de_b.py) | Corriente que produce un campo B = (k/s) ẑ |
| [04](electromagnetismo/04_bobinas_de_helmholtz.py) | Bobinas de Helmholtz |
| [05](electromagnetismo/05_potencial_vectorial_solenoide.py) | Potencial vectorial de un solenoide ideal |
| [06](electromagnetismo/06_potencial_vectorial_cable.py) | Cable finito: expresión exacta contra aproximada |
| [07](electromagnetismo/07_alambre_infinito.py) | Alambre infinito |
| [08](electromagnetismo/08_rondana_magnetizada.py) | Rondana magnetizada |
| [09](electromagnetismo/09_gradiente_de_r.py) | Gradiente de r |
| [10](electromagnetismo/10_dipolo_magnetico.py) | Dipolo magnético |
| [11](electromagnetismo/11_solenoide_con_nucleo.py) | Solenoide con y sin núcleo magnetizado |

**[Variable compleja](variable_compleja/)**

| Programa | Qué muestra |
|---|---|
| [01](variable_compleja/01_euler_y_de_moivre.py) | Fórmula de Euler y De Moivre |
| [02](variable_compleja/02_regiones_del_plano.py) | Regiones abiertas y conexas del plano |
| [03](variable_compleja/03_argumento_y_corte_de_rama.py) | Argumento principal y corte de rama |
| [04](variable_compleja/04_campo_de_z_cuadrada.py) | Campo vectorial asociado a z² |

**[Física estadística](fisica_estadistica/)**

- [Fermi-Dirac y Bose-Einstein](fisica_estadistica/fermi_dirac_y_bose_einstein.ipynb): ocupación media de cada estado.

## Cómo correrlo

```bash
pip install -r requirements.txt
python electromagnetismo/04_bobinas_de_helmholtz.py
```

Para volver a crear las gráficas de los programas en `figuras/`:

```bash
python generar_figuras.py
```

## Autor

Omar García · [github.com/omargah](https://github.com/omargah)
