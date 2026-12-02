import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas, cuota", [(1, 100000), (2, 50000), (3, 33334)])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas, cuota):
    assert calcular_plan(100000, cuotas) == {"interes": 0, "total": 100000, "cuota": cuota}


def test_cuarta_cuota_cobra_interes_mensual_simple():
    assert calcular_plan(100000, 4) == {"interes": 6000, "total": 106000, "cuota": 26500}


def test_interes_crece_linealmente_con_las_cuotas():
    assert calcular_plan(1000, 48) == {"interes": 720, "total": 1720, "cuota": 36}


def test_interes_redondea_la_mitad_hacia_arriba():
    assert calcular_plan(75, 4) == {"interes": 5, "total": 80, "cuota": 20}


def test_interes_menor_a_medio_peso_se_redondea_a_cero():
    assert calcular_plan(1, 4)["interes"] == 0


def test_valor_de_la_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(100, 3)["cuota"] == 34
    assert calcular_plan(1000, 4) == {"interes": 60, "total": 1060, "cuota": 265}
    assert calcular_plan(1001, 4)["cuota"] == 266


@pytest.mark.parametrize("monto, cuotas", [(1, 1), (100_000_000, 48)])
def test_limites_validos(monto, cuotas):
    plan = calcular_plan(monto, cuotas)
    assert plan["total"] == monto + plan["interes"]


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "100", None, True])
def test_monto_fuera_de_rango_o_invalido_es_error(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 3)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "3", None, True])
def test_cuotas_fuera_de_rango_o_invalidas_es_error(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1000, cuotas)
