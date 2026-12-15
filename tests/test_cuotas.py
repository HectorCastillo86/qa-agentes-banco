import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobran_interes(cuotas):
    assert calcular_plan(1000, cuotas) == {"interes": 0, "total": 1000, "cuota": -(-1000 // cuotas)}


def test_cuarta_cuota_cobra_uno_coma_cinco_por_ciento_mensual_simple():
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}


def test_interes_se_redondea_al_peso_mitad_hacia_arriba():
    # 50 * 1,5 % * 6 = 4,5 -> 5 (no 4 como redondeo bancario)
    assert calcular_plan(50, 6) == {"interes": 5, "total": 55, "cuota": 10}


def test_cuota_se_redondea_hacia_arriba():
    # 1000 / 3 = 333,33 -> 334
    assert calcular_plan(1000, 3)["cuota"] == 334
    # 1076 / 5 = 215,2 -> 216
    assert calcular_plan(1001, 5) == {"interes": 75, "total": 1076, "cuota": 216}


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (1000, 1), (1000, 48)])
def test_limites_validos_se_aceptan(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] == plan["interes"] + monto


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "1000", True, None])
def test_monto_fuera_de_rango_o_no_entero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, 49, -1, 2.0, "3", True, None])
def test_cuotas_fuera_de_rango_o_no_entero_es_error(cuotas):
    with pytest.raises(ValueError):
        calcular_plan(1000, cuotas)
