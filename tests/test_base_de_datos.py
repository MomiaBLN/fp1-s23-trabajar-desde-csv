"""Sesión 24: la tabla con normas da las mismas respuestas que la sesión 23."""
import sqlite3

import pytest

from importar import importar


@pytest.fixture
def bd(tmp_path):
    return str(tmp_path / "partidas.db")


def preguntar(ruta, consulta):
    with sqlite3.connect(ruta) as conexion:
        return conexion.execute(consulta).fetchall()


def test_sin_normas_entran_datos_que_no_son_partidas(bd):
    guardadas, rechazos = importar("tabla_sin_normas.sql", ruta_bd=bd)
    assert guardadas == 197 and len(rechazos) == 3
    # «abc» se guarda como texto y en SQLite el texto va después de los números
    assert preguntar(bd, "SELECT jugador, puntos FROM partidas ORDER BY puntos DESC LIMIT 1") == [("Hugo", "abc")]


def test_con_normas_195_validas_y_5_rechazadas(bd):
    guardadas, rechazos = importar("tabla_con_normas.sql", ruta_bd=bd)
    assert guardadas == 195
    assert [numero for numero, _, _ in rechazos] == [19, 60, 101, 142, 183]
    assert [quien for _, quien, _ in rechazos].count("la base de datos") == 2


def test_mismas_respuestas_que_la_sesion_23(bd):
    importar("tabla_con_normas.sql", ruta_bd=bd)
    assert preguntar(bd, "SELECT jugador, puntos FROM partidas ORDER BY puntos DESC LIMIT 1") == [("Íñigo", 9996)]
    assert preguntar(bd, "SELECT COUNT(*) FROM partidas WHERE jugador = 'Zoe'") == [(12,)]
    assert round(preguntar(bd, "SELECT AVG(puntos) FROM partidas")[0][0], 1) == 5427.5


@pytest.mark.parametrize("fila", [
    ("Ana", 12000, "2026-12-21", 300),   # puntos fuera de rango
    ("Ana", 100, "2026-11-31", 300),     # fecha que no existe
    ("", 100, "2026-12-21", 300),        # jugador vacío
    ("Ana", 100, "2026-12-21", 0),       # duración 0
])
def test_la_tabla_rechaza_lo_que_incumple_las_normas(bd, fila):
    importar("tabla_con_normas.sql", ruta_bd=bd)
    with sqlite3.connect(bd) as conexion, pytest.raises(sqlite3.IntegrityError):
        conexion.execute("INSERT INTO partidas VALUES (?, ?, ?, ?)", fila)
