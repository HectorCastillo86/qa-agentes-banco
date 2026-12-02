import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(900, cuotas)
    assert plan == {"interes": 0, "total": 900, "cuota": 900 // cuotas}


def test_cuarta_cuota_cobra_interes_mensual_simple():
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}


def test_interes_crece_con_el_numero_de_cuotas():
    assert calcular_plan(1000, 48) == {"interes": 720, "total": 1720, "cuota": 36}


def test_interes_redondea_mitad_hacia_arriba():
    # 100 * 0,015 * 7 = 10,5 -> 11 (el redondeo bancario daría 10)
    plan = calcular_plan(100, 7)
    assert plan["interes"] == 11
    assert plan["total"] == 111


def test_interes_redondea_al_peso_inferior_bajo_la_mitad():
    # 10 * 0,015 * 4 = 0,6 -> 1
    assert calcular_plan(10, 4)["interes"] == 1
    # 20 * 0,015 * 4 = 1,2 -> 1
    assert calcular_plan(20, 4)["interes"] == 1


def test_cuota_se_redondea_hacia_arriba_sin_interes():
    assert calcular_plan(10, 3)["cuota"] == 4


def test_cuota_se_redondea_hacia_arriba_con_interes():
    # total 106 / 4 = 26,5 -> 27
    assert calcular_plan(100, 4) == {"interes": 6, "total": 106, "cuota": 27}


def test_cuota_con_division_exacta_no_suma_un_peso():
    assert calcular_plan(1000, 4)["cuota"] == 265


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48)])
def test_limites_validos(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] == monto + plan["interes"]


def test_monto_maximo_con_48_cuotas():
    assert calcular_plan(100_000_000, 48) == {
        "interes": 72_000_000, "total": 172_000_000, "cuota": 3_583_334,
    }


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "100", None, True])
def test_monto_invalido_lanza_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_invalidas_lanzan_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
