class Atraccion:

    def __init__(self, nombre, zona):

        # Comprobar el nombre
        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser un texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacio")

        # Comprobar la zona
        if not isinstance(zona, str):
            raise TypeError("La zona debe ser un texto")

        if zona.strip() == "":
            raise ValueError("La zona no puede estar vacia")

        # Guardar los atributos
        self.nombre = nombre
        self.zona = zona
    