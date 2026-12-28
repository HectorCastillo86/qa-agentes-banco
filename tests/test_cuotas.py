import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobran_interes(cuotas):
    plan = calcular_plan(1000, cuotas)

    assert plan["interes"] == 0
    assert plan["total"] == 1000


def test_desde_la_cuarta_cuota_se_cobra_interes():
    assert calcular_plan(1000, 4)["interes"] > 0


def test_cuota_sin_interes_se_redondea_hacia_arriba_con_resto():
    plan = calcular_plan(1000, 3)

    assert plan["cuota"] == 334


def test_cuota_exacta_no_suma_un_peso_de_mas():
    plan = calcular_plan(999, 3)

    assert plan["cuota"] == 333


def test_una_sola_cuota_devuelve_el_monto_completo():
    plan = calcular_plan(1000, 1)

    assert plan == {"interes": 0, "total": 1000, "cuota": 1000}


def test_maximo_admitido_de_cuotas_y_monto_se_calcula_sin_error():
    plan = calcular_plan(100_000_000, 48)

    assert plan["total"] == plan["interes"] + 100_000_000
    assert plan["cuota"] * 48 >= plan["total"]


@pytest.mark.parametrize("monto", [0, -1, 100_000_001])
def test_monto_fuera_de_rango_es_error(monto):
    with pytest.raises(ValueError):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, 49])
def test_cuotas_fuera_de_rango_es_error(cuotas):
    with pytest.raises(ValueError):
        calcular_plan(1000, cuotas)


@pytest.mark.parametrize("monto, cuotas", [(1.5, 3), (True, 3), (1000, 2.0), (1000, True)])
def test_tipos_no_enteros_son_error(monto, cuotas):
    with pytest.raises(ValueError):
        calcular_plan(monto, cuotas)
