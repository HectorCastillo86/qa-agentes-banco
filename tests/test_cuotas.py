import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    assert calcular_plan(900, cuotas) == {"interes": 0, "total": 900, "cuota": 900 // cuotas}


def test_desde_la_cuarta_cuota_cobra_interes_simple_mensual():
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}


def test_interes_crece_linealmente_con_las_cuotas():
    assert calcular_plan(1000, 48)["interes"] == 720


def test_interes_redondea_la_mitad_hacia_arriba():
    assert calcular_plan(100, 11) == {"interes": 17, "total": 117, "cuota": 11}


def test_interes_redondea_al_peso_mas_cercano():
    assert calcular_plan(10, 5)["interes"] == 1
    assert calcular_plan(10, 4)["interes"] == 1


def test_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(100, 3)["cuota"] == 34
    assert calcular_plan(10, 5)["cuota"] == 3


def test_cuota_exacta_no_se_sube():
    assert calcular_plan(100, 2)["cuota"] == 50


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (100_000_000, 1), (1, 48)])
def test_acepta_los_limites_del_rango(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] == monto + plan["interes"]
    assert plan["cuota"] * cuotas >= plan["total"] > (plan["cuota"] - 1) * cuotas


def test_monto_maximo_con_cuotas_maximas():
    assert calcular_plan(100_000_000, 48) == {
        "interes": 72_000_000, "total": 172_000_000, "cuota": 3_583_334,
    }


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "100", None, True])
def test_monto_invalido_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_invalidas_son_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
