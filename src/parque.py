from .atraccion import Atraccion

ATRACCIONES = [
    Atraccion("Yabba Dabba doo", 30, 5),
    Atraccion("Academia pilotos", 15, 8),
    Atraccion("A toda máquina", 20, 10),
    Atraccion("Lindo gatito", 10, 7),
    Atraccion("Emergencias", 25, 12),
    Atraccion("Cartoon Carousel", 5, 3),
    Atraccion("Rápidos ACME", 34, 12),
    Atraccion("Correcaminos", 40, 15),
    Atraccion("Paseo en autobús", 12, 6),
    Atraccion("Marvin el marciano", 25, 10),
    Atraccion("Captura de Gossamer", 18, 9),
    Atraccion("Coches Locos", 22, 11),
    Atraccion("Correo Aéreo", 20, 9),
    Atraccion("Zona de explosión", 27, 6),
    Atraccion("Convoy de Camiones", 30, 9),
    Atraccion("Tea party mistery", 21, 10),
    Atraccion("Picnic en el parque", 35, 2),
    Atraccion("La aventura de Scooby Doo", 19, 8),
    Atraccion("Rio Bravo", 20, 12),
    Atraccion("Los carros de la mina", 30, 15),
    Atraccion("Coaster Express", 31, 12),
    Atraccion("Cataratas salvajes", 24, 10),
    Atraccion("Batman Gotham City", 19, 19),
    Atraccion("Venganza de Enigma", 23, 10),
    Atraccion("Mr Freeze", 28, 18),
    Atraccion("Lex Luthor", 23, 15),
    Atraccion("Superman", 25, 13),
    Atraccion("Shadows of Arkham", 26, 17),
    Atraccion("Hotel Embrujado", 25, 9),
    Atraccion("Stunt Fall", 20, 15),
    Atraccion("Cine Tour", 22, 12),
    Atraccion("Coches de choque", 7, 5)
]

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