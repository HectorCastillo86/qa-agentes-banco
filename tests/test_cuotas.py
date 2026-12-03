import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(300_000, cuotas)

    assert plan["interes"] == 0
    assert plan["total"] == 300_000
    assert plan["cuota"] == 300_000 // cuotas


def test_desde_la_cuarta_cuota_cobra_interes():
    plan = calcular_plan(100_000, 4)

    assert plan["interes"] > 0
    assert plan["total"] == 100_000 + plan["interes"]


def test_interes_es_entero_en_pesos():
    plan = calcular_plan(100_001, 5)

    assert isinstance(plan["interes"], int)
    assert plan["total"] == 100_001 + plan["interes"]


@pytest.mark.parametrize("monto, cuotas, esperada", [
    (100, 3, 34),
    (10, 3, 4),
    (100, 1, 100),
    (1, 2, 1),
    (300, 3, 100),
])
def test_cuota_se_redondea_hacia_arriba(monto, cuotas, esperada):
    assert calcular_plan(monto, cuotas)["cuota"] == esperada


@pytest.mark.parametrize("monto, cuotas", [(100_001, 7), (999_999, 48), (1, 4), (12_345, 10)])
def test_cuota_con_interes_es_el_techo_del_total(monto, cuotas):
    plan = calcular_plan(monto, cuotas)

    assert plan["cuota"] * cuotas >= plan["total"]
    assert (plan["cuota"] - 1) * cuotas < plan["total"]


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (1, 48), (100_000_000, 1)])
def test_acepta_los_limites_del_rango(monto, cuotas):
    plan = calcular_plan(monto, cuotas)

    assert plan["cuota"] >= 1


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "1000", None, True])
def test_monto_fuera_de_rango_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_fuera_de_rango_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
