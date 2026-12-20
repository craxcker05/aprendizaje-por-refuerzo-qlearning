"""Entorno propio de aprendizaje por refuerzo: inventario de una tienda.

Cada mañana el agente decide cuántas unidades pedir. El pedido llega de
inmediato, durante el día los clientes compran y por la noche se paga el
almacenamiento de lo que sobró. Está hecho con Python y NumPy, sin Gymnasium.

MDP
    Estado (S):      (stock, día de la semana), con stock de 0 a 30 y día de 0 (lunes) a 6 (domingo)
    Acciones (A):    0, 1, 2, 3  ->  pedir 0, 5, 10 o 15 unidades
    Transición (P):  stock' = min(stock + pedido, 30) - ventas; la demanda es Poisson según el día
    Recompensa (R):  ganancia del día en dólares (ver método _recompensa)
"""
import numpy as np

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


class TiendaInventario:
    """Tienda con un solo producto, bodega limitada y demanda aleatoria."""

    CAPACIDAD = 30
    PEDIDOS = (0, 5, 10, 15)                    # unidades que pide cada acción
    DEMANDA_MEDIA = (4, 4, 5, 5, 8, 11, 7)      # de lunes a domingo
    DIAS_EPISODIO = 30

    PRECIO = 5.0             # ingreso por unidad vendida
    COSTO_UNIDAD = 3.0       # compra de cada unidad al proveedor
    COSTO_ENVIO = 4.0        # costo fijo cada vez que se pide
    COSTO_ALMACEN = 0.2      # por unidad que pasa la noche en bodega
    COSTO_QUIEBRE = 2.0      # por cliente que se va sin el producto

    def __init__(self, recompensa="ganancia", semilla=None):
        if recompensa not in ("ganancia", "solo_almacen"):
            raise ValueError("recompensa debe ser 'ganancia' o 'solo_almacen'")
        self.recompensa = recompensa
        self.rng = np.random.default_rng(semilla)
        self.n_estados = (self.CAPACIDAD + 1, len(DIAS))
        self.n_acciones = len(self.PEDIDOS)
        self.reset()

    def reset(self, semilla=None):
        """Inicia un episodio con stock y día al azar. Devuelve el estado."""
        if semilla is not None:
            self.rng = np.random.default_rng(semilla)
        self.stock = int(self.rng.integers(0, self.CAPACIDAD + 1))
        self.dia = int(self.rng.integers(0, len(DIAS)))
        self.dias_jugados = 0
        self.info = {}
        return self.stock, self.dia

    def step(self, accion):
        """Avanza un día. Devuelve (estado, recompensa, done)."""
        if accion not in range(self.n_acciones):
            raise ValueError(f"Acción no válida: {accion}")
        pedido = self.PEDIDOS[accion]
        disponible = min(self.stock + pedido, self.CAPACIDAD)  # lo que no cabe se pierde
        demanda = int(self.rng.poisson(self.DEMANDA_MEDIA[self.dia]))

        ventas = min(disponible, demanda)
        perdidas = demanda - ventas
        sobrante = disponible - ventas
        ganancia = self._ganancia(pedido, ventas, perdidas, sobrante)
        recompensa = ganancia if self.recompensa == "ganancia" else -self.COSTO_ALMACEN * sobrante

        # Detalle del día: sirve para mostrarlo, el agente no lo usa
        self.info = {"pedido": pedido, "demanda": demanda, "ventas": ventas,
                     "ventas_perdidas": perdidas, "ganancia": ganancia}
        self.stock = sobrante
        self.dia = (self.dia + 1) % len(DIAS)
        self.dias_jugados += 1
        done = self.dias_jugados >= self.DIAS_EPISODIO
        return (self.stock, self.dia), recompensa, done

    def _ganancia(self, pedido, ventas, perdidas, sobrante):
        """Ingresos menos compra, envío, almacenamiento y clientes perdidos."""
        return (self.PRECIO * ventas
                - self.COSTO_UNIDAD * pedido
                - (self.COSTO_ENVIO if pedido > 0 else 0.0)
                - self.COSTO_ALMACEN * sobrante
                - self.COSTO_QUIEBRE * perdidas)
