import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    assert calcular_plan(1000, cuotas)["interes"] == 0


def test_cuota_se_redondea_hacia_arriba_sin_interes():
    assert calcular_plan(1000, 3) == {"interes": 0, "total": 1000, "cuota": 334}


def test_una_cuota_es_el_monto_completo():
    assert calcular_plan(1000, 1) == {"interes": 0, "total": 1000, "cuota": 1000}


def test_cuarta_cuota_cobra_interes_mensual_simple():
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}


def test_interes_crece_con_el_numero_de_cuotas():
    assert calcular_plan(1000, 10)["interes"] == 150


def test_interes_redondea_al_peso_hacia_arriba_en_la_mitad():
    assert calcular_plan(100, 7) == {"interes": 11, "total": 111, "cuota": 16}


def test_interes_redondea_al_peso_mas_cercano_hacia_abajo():
    assert calcular_plan(30, 5)["interes"] == 2


def test_interes_menor_a_medio_peso_se_redondea_a_cero():
    assert calcular_plan(1, 4)["interes"] == 0


def test_interes_sobre_medio_peso_se_redondea_a_uno():
    assert calcular_plan(10, 4)["interes"] == 1


def test_cuota_redondea_hacia_arriba_con_interes():
    # total 12 en 10 cuotas: 1,2 -> 2
    assert calcular_plan(10, 10) == {"interes": 2, "total": 12, "cuota": 2}


def test_limites_validos():
    assert calcular_plan(1, 1)["cuota"] == 1
    plan = calcular_plan(100_000_000, 48)
    assert plan["interes"] == 72_000_000
    assert plan["total"] == 172_000_000
    assert plan["cuota"] == 3_583_334


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 1.5, "100", None, True])
def test_monto_invalido_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_invalidas_son_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
