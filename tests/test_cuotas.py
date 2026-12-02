import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(1000, cuotas)
    assert plan["interes"] == 0
    assert plan["total"] == 1000


def test_cuarta_cuota_cobra_interes_mensual_simple():
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}


def test_interes_crece_con_el_numero_de_cuotas():
    assert calcular_plan(100000, 12) == {"interes": 18000, "total": 118000, "cuota": 9834}


def test_interes_redondea_al_peso_mitad_hacia_arriba():
    assert calcular_plan(10, 10)["interes"] == 2  # 1,5 -> 2
    assert calcular_plan(100, 5)["interes"] == 8  # 7,5 -> 8
    assert calcular_plan(10, 4)["interes"] == 1  # 0,6 -> 1
    assert calcular_plan(10, 5)["interes"] == 1  # 0,75 -> 1


def test_interes_redondea_hacia_abajo_bajo_la_mitad():
    assert calcular_plan(10, 6)["interes"] == 1  # 0,9 -> 1
    assert calcular_plan(30, 4)["interes"] == 2  # 1,8 -> 2
    assert calcular_plan(20, 4)["interes"] == 1  # 1,2 -> 1


def test_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(10, 3)["cuota"] == 4
    assert calcular_plan(100, 3)["cuota"] == 34


def test_cuota_exacta_no_se_sube():
    assert calcular_plan(900, 3)["cuota"] == 300


@pytest.mark.parametrize("cuotas", [1, 48])
def test_cuotas_limites_validos(cuotas):
    assert calcular_plan(1000, cuotas)["total"] >= 1000


def test_monto_limites_validos():
    assert calcular_plan(1, 1) == {"interes": 0, "total": 1, "cuota": 1}
    assert calcular_plan(100_000_000, 48)["interes"] == 72_000_000


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 1000.5, "1000", None, True])
def test_monto_invalido_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_invalidas_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
