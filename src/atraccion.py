class Atraccion:

    def __init__(self, nombre, espera, duracion):

        # Comprobar el nombre
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser un texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacio")

        # Comprobar el tiempo de espera
        if not isinstance(espera, int) or isinstance(espera, bool):
            raise TypeError("La espera debe ser un numero entero")

        if espera < 0:
            raise ValueError("La espera no puede ser negativa")

        # Comprobar la duracion
        if not isinstance(duracion, int) or isinstance(duracion, bool):
            raise TypeError("La duracion debe ser un numero entero")

        if duracion <= 0:
            raise ValueError("La duracion debe ser mayor que cero")

        # Guardar los atributos
        self.nombre = nombre
        self.espera = espera
        self.duracion = duracion

    