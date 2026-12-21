import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("monto, cuotas, esperado", [
    (1000, 1, {"interes": 0, "total": 1000, "cuota": 1000}),
    (1000, 3, {"interes": 0, "total": 1000, "cuota": 334}),
    (900, 3, {"interes": 0, "total": 900, "cuota": 300}),
])
def test_hasta_tres_cuotas_no_cobra_interes(monto, cuotas, esperado):
    assert calcular_plan(monto, cuotas) == esperado


@pytest.mark.parametrize("monto, cuotas, esperado", [
    (1000, 4, {"interes": 60, "total": 1060, "cuota": 265}),
    (1000, 10, {"interes": 150, "total": 1150, "cuota": 115}),
    (1000, 12, {"interes": 180, "total": 1180, "cuota": 99}),
])
def test_desde_cuarta_cuota_cobra_uno_coma_cinco_por_ciento_mensual_simple(monto, cuotas, esperado):
    assert calcular_plan(monto, cuotas) == esperado


def test_interes_se_redondea_al_peso_mitad_hacia_arriba():
    # 100 * 1,5 % * 7 = 10,5 -> 11 (no 10 como haría el redondeo bancario)
    assert calcular_plan(100, 7) == {"interes": 11, "total": 111, "cuota": 16}


def test_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(1001, 4) == {"interes": 60, "total": 1061, "cuota": 266}


def test_limite_superior_de_monto_y_cuotas():
    assert calcular_plan(100_000_000, 48) == {
        "interes": 72_000_000,
        "total": 172_000_000,
        "cuota": 3_583_334,
    }


@pytest.mark.parametrize("monto, cuotas", [
    (0, 1),
    (100_000_001, 1),
    (-5, 1),
    (1.5, 1),
    (True, 1),
    (1000, 0),
    (1000, 49),
    (1000, 2.0),
    (1000, True),
])
def test_entradas_fuera_de_rango_o_de_tipo_lanzan_error(monto, cuotas):
    with pytest.raises(ValueError):
        calcular_plan(monto, cuotas)
