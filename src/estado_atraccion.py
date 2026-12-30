from datetime import datetime

from .atraccion import Atraccion


class EstadoAtraccion:

    def __init__(self, atraccion, espera, disponible, fecha_hora_consulta):

        # Comprobar la atraccion
        if not isinstance(atraccion, Atraccion):
            raise TypeError("El elemento debe ser una atraccion")

        # Comprobar el tiempo de espera
        if espera is not None:

            if not isinstance(espera, int) or isinstance(espera, bool):
                raise TypeError("La espera debe ser un numero entero")

            if espera < 0:
                raise ValueError("La espera no puede ser negativa")

        # Comprobar la disponibilidad
        if not isinstance(disponible, bool):
            raise TypeError("La disponibilidad debe ser booleana")

        # Comprobar la fecha y hora
        if not isinstance(fecha_hora_consulta, datetime):
            raise TypeError("La fecha debe ser un objeto datetime")

        # Guardar los atributos
        self.atraccion = atraccion
        self.espera = espera
        self.disponible = disponible
        self.fecha_hora_consulta = fecha_hora_consulta