import pytest

from src.atraccion import Atraccion


def test_crear_atraccion():

    atraccion = Atraccion("Batman Gotham City", 19, 19)

    assert atraccion.nombre == "Batman Gotham City"
    assert atraccion.espera == 19
    assert atraccion.duracion == 19


def test_nombre_vacio():

    with pytest.raises(ValueError):
        Atraccion("", 19, 19)


def test_espera_negativa():

    with pytest.raises(ValueError):
        Atraccion("Batman", -5, 19)


def test_duracion_cero():

    with pytest.raises(ValueError):
        Atraccion("Batman", 19, 0)


def test_duracion_negativa():

    with pytest.raises(ValueError):
        Atraccion("Batman", 19, -5)


def test_espera_no_entera():

    with pytest.raises(TypeError):
        Atraccion("Batman", "19", 19)


def test_duracion_no_entera():

    with pytest.raises(TypeError):
        Atraccion("Batman", 19, "19")