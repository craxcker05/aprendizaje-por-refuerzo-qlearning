# Q-Learning: diagnóstico, MountainCar y un entorno propio

Tarea complementaria de **Aprendizaje por Refuerzo**, materia Base de Conocimiento.

Escuela Superior Politécnica de Chimborazo · Facultad de Informática y Electrónica · Carrera de Software
**Estudiante:** Edison Carpio (7532) · **Docente:** Ing. Isaac Torres

| Parte | Qué contiene | Resultado |
|---|---|---|
| **A** | Diagnóstico de un agente roto en CartPole con 4 errores | De 9 a 158 pasos en promedio |
| **B** | Q-Learning en MountainCar-v0 | Llega a la meta entre el 97 % y el 100 % de las veces |
| **C** | Entorno propio: inventario de una tienda | 288 USD por episodio, el 97 % de la política óptima |

## Contenido

| Archivo | Descripción |
|---|---|
| [`qlearning.ipynb`](qlearning.ipynb) | Notebook con las tres partes, ya ejecutado |
| [`entorno_inventario.py`](entorno_inventario.py) | Entorno propio con `reset()` y `step()`, sin Gymnasium |
| [`figuras/`](figuras) | Gráficos generados por el notebook |

## Cómo ejecutarlo

Probado con Python 3.12.

```bash
git clone https://github.com/craxcker05/aprendizaje-por-refuerzo-qlearning.git
cd aprendizaje-por-refuerzo-qlearning
pip install -r requirements.txt
jupyter notebook qlearning.ipynb
```

En Jupyter: **Run → Run All Cells**. Entrena más de 20 agentes: tarda alrededor de un minuto en un portátil enchufado y bastante más con batería. Las semillas son fijas, así que los resultados se repiten.

![Agente roto y corregido](figuras/01_roto_vs_corregido.png)
