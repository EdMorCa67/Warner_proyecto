import pytest

from src.atraccion import Atraccion


def test_crear_atraccion():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    assert atraccion.nombre == "Batman Gotham City Escape"
    assert atraccion.zona == "DC Super Heroes World"


def test_nombre_no_es_texto():

    with pytest.raises(TypeError):
        Atraccion(123, "DC Super Heroes World")


def test_nombre_vacio():

    with pytest.raises(ValueError):
        Atraccion("", "DC Super Heroes World")


def test_zona_no_es_texto():

    with pytest.raises(TypeError):
        Atraccion("Batman Gotham City Escape", 123)


def test_zona_vacia():

    with pytest.raises(ValueError):
        Atraccion("Batman Gotham City Escape", "")