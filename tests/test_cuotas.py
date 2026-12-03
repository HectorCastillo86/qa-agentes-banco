import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(300_000, cuotas)
    assert plan == {"interes": 0, "total": 300_000, "cuota": 300_000 // cuotas}


def test_desde_la_cuarta_cuota_se_cobra_interes():
    plan = calcular_plan(100_000, 4)
    assert plan["interes"] > 0
    assert plan["total"] == 100_000 + plan["interes"]


@pytest.mark.parametrize("monto, cuotas, cuota", [
    (10, 3, 4),     # 3,33 sube
    (100, 3, 34),   # 33,33 sube
    (100, 2, 50),   # exacta, no sube
    (1, 3, 1),
])
def test_valor_de_cuota_se_redondea_hacia_arriba(monto, cuotas, cuota):
    assert calcular_plan(monto, cuotas)["cuota"] == cuota


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48)])
def test_limites_validos_se_aceptan(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["cuota"] * cuotas >= plan["total"] > plan["cuota"] * (cuotas - 1)


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "1000", None, True])
def test_monto_fuera_de_rango_o_no_entero_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 2.5, "3", None, True])
def test_cuotas_fuera_de_rango_o_no_enteras_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
