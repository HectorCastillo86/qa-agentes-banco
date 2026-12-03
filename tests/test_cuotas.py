import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(900_000, cuotas)
    assert plan["interes"] == 0
    assert plan["total"] == 900_000
    assert plan["cuota"] == 900_000 // cuotas


def test_desde_la_cuarta_cuota_cobra_interes():
    assert calcular_plan(100_000, 4)["interes"] > 0


def test_la_cuota_se_redondea_hacia_arriba():
    plan = calcular_plan(100, 3)
    assert plan["total"] == 100
    assert plan["cuota"] == 34


def test_cuota_exacta_no_se_redondea():
    assert calcular_plan(99, 3)["cuota"] == 33


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (1, 48), (100_000_000, 1)])
def test_limites_validos_se_aceptan(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] == monto + plan["interes"]
    assert plan["cuota"] * cuotas >= plan["total"]


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 1000.5, "1000", None, True])
def test_monto_fuera_de_rango_o_invalido_es_error(monto):
    with pytest.raises(ValueError):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_fuera_de_rango_o_invalidas_es_error(cuotas):
    with pytest.raises(ValueError):
        calcular_plan(1000, cuotas)
