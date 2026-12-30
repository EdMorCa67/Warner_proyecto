import pytest

from datetime import datetime

from src.atraccion import Atraccion
from src.estado_atraccion import EstadoAtraccion


def test_crear_estado_atraccion():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    fecha = datetime(2026, 12, 30, 12, 0)

    estado = EstadoAtraccion(
        atraccion,
        35,
        True,
        fecha
    )

    assert estado.atraccion == atraccion
    assert estado.espera == 35
    assert estado.disponible is True
    assert estado.fecha_hora_consulta == fecha


def test_espera_no_entera():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    fecha = datetime(2026, 12, 30, 12, 0)

    with pytest.raises(TypeError):
        EstadoAtraccion(atraccion, "35", True, fecha)


def test_espera_negativa():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    fecha = datetime(2026, 12, 30, 12, 0)

    with pytest.raises(ValueError):
        EstadoAtraccion(atraccion, -5, True, fecha)


def test_espera_no_disponible():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    fecha = datetime(2026, 12, 30, 12, 0)

    estado = EstadoAtraccion(
        atraccion,
        None,
        False,
        fecha
    )

    assert estado.espera is None
    assert estado.disponible is False


def test_disponible_no_es_booleano():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    fecha = datetime(2026, 12, 30, 12, 0)

    with pytest.raises(TypeError):
        EstadoAtraccion(atraccion, 35, "Si", fecha)


def test_fecha_no_es_datetime():

    atraccion = Atraccion(
        "Batman Gotham City Escape",
        "DC Super Heroes World"
    )

    with pytest.raises(TypeError):
        EstadoAtraccion(atraccion, 35, True, "30/12/2026")