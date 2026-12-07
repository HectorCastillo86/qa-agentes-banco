import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(90_000, cuotas)

    assert plan == {"interes": 0, "total": 90_000, "cuota": 90_000 // cuotas}


def test_desde_la_cuarta_cuota_cobra_interes_simple_mensual():
    assert calcular_plan(100_000, 4) == {"interes": 6_000, "total": 106_000, "cuota": 26_500}


def test_interes_crece_con_el_numero_de_cuotas():
    assert calcular_plan(100_000, 48)["interes"] == 72_000


def test_interes_se_redondea_al_peso_con_mitad_hacia_arriba():
    # 100 * 1,5 % * 7 = 10,5 -> 11
    assert calcular_plan(100, 7)["interes"] == 11


def test_interes_fraccionario_menor_a_la_mitad_se_redondea_hacia_abajo():
    # 30 * 1,5 % * 5 = 2,25 -> 2
    assert calcular_plan(30, 5)["interes"] == 2


def test_valor_de_la_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(10, 3)["cuota"] == 4


def test_cuota_exacta_no_se_redondea():
    assert calcular_plan(9, 3)["cuota"] == 3


def test_cuota_con_interes_se_redondea_hacia_arriba():
    # total 111 / 7 = 15,857 -> 16
    assert calcular_plan(100, 7) == {"interes": 11, "total": 111, "cuota": 16}


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48), (1, 48), (100_000_000, 1)])
def test_acepta_los_limites_del_rango(monto, cuotas):
    plan = calcular_plan(monto, cuotas)

    assert plan["total"] == monto + plan["interes"]
    assert plan["cuota"] * cuotas >= plan["total"]


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "1000", None, True])
def test_monto_fuera_de_rango_o_no_entero_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 2.5, "3", None, True])
def test_cuotas_fuera_de_rango_o_no_enteras_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
