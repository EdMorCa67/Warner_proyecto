from .atraccion import Atraccion


class Parque:

    def __init__(self, atracciones=None):

        # Crear una lista vacía de atracciones
        self.atracciones = []

        # Si recibimos una lista de atracciones, las añadimos
        if atracciones is not None:

            if not isinstance(atracciones, list):
                raise TypeError("Las atracciones deben estar en una lista")

            for atraccion in atracciones:
                self.agregar_atraccion(atraccion)

    def obtener_atracciones(self):

        return self.atracciones.copy()

    def cantidad_atracciones(self):

        return len(self.atracciones)

    def agregar_atraccion(self, atraccion):

        if not isinstance(atraccion, Atraccion):
            raise TypeError("El elemento debe ser una atraccion")

        self.atracciones.append(atraccion)