from src.atraccion import Atraccion
from src.parque import Parque


def test_crear_parque_vacio():
    parque = Parque()

    assert parque.cantidad_atracciones() == 0


def test_crear_parque_con_atracciones():
    atraccion1 = Atraccion("Batman Gotham City", 19, 19)
    atraccion2 = Atraccion("Superman", 25, 13)

    parque = Parque([atraccion1, atraccion2])

    assert parque.cantidad_atracciones() == 2


def test_obtener_atracciones():
    atraccion1 = Atraccion("Batman Gotham City", 19, 19)
    atraccion2 = Atraccion("Superman", 25, 13)

    parque = Parque([atraccion1, atraccion2])

    atracciones = parque.obtener_atracciones()

    assert atracciones == [atraccion1, atraccion2]


def test_agregar_atraccion():
    parque = Parque()

    atraccion = Atraccion("Batman Gotham City", 19, 19)

    parque.agregar_atraccion(atraccion)

    assert parque.cantidad_atracciones() == 1


def test_agregar_elemento_no_atraccion():
    parque = Parque()

    try:
        parque.agregar_atraccion("Batman Gotham City")
        assert False
    except TypeError:
        assert True