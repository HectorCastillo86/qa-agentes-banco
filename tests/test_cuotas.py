import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(900, cuotas)
    assert plan["interes"] == 0
    assert plan["total"] == 900
    assert plan["cuota"] == 900 // cuotas


@pytest.mark.parametrize("monto, cuotas, cuota", [(100, 3, 34), (100, 2, 50), (1, 3, 1), (10, 1, 10)])
def test_cuota_se_redondea_hacia_arriba(monto, cuotas, cuota):
    assert calcular_plan(monto, cuotas)["cuota"] == cuota


def test_cuarta_cuota_cobra_interes():
    plan = calcular_plan(1000, 4)
    assert plan["interes"] > 0
    assert plan["total"] == 1000 + plan["interes"]


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (1, 48), (100_000_000, 1)])
def test_limites_validos_se_aceptan(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] >= monto
    assert plan["cuota"] * cuotas >= plan["total"]


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "100", None, True])
def test_monto_fuera_de_rango_o_invalido_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_fuera_de_rango_o_invalidas_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
