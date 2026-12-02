import pytest

from pagos.cuotas import calcular_plan


@pytest.mark.parametrize("cuotas", [1, 2, 3])
def test_hasta_tres_cuotas_no_cobra_interes(cuotas):
    plan = calcular_plan(90_000, cuotas)
    assert plan == {"interes": 0, "total": 90_000, "cuota": 90_000 // cuotas}


def test_cuarta_cuota_cobra_interes_mensual_simple():
    assert calcular_plan(100_000, 4) == {"interes": 6_000, "total": 106_000, "cuota": 26_500}


def test_interes_crece_con_el_numero_de_cuotas():
    assert calcular_plan(1_000, 48) == {"interes": 720, "total": 1_720, "cuota": 36}


def test_interes_se_redondea_al_peso_con_mitad_hacia_arriba():
    assert calcular_plan(100, 7)["interes"] == 11


def test_interes_fraccionario_se_redondea_al_peso_mas_cercano():
    assert calcular_plan(10, 4)["interes"] == 1
    assert calcular_plan(10, 5)["interes"] == 1


def test_cuota_se_redondea_hacia_arriba():
    assert calcular_plan(100, 3)["cuota"] == 34
    assert calcular_plan(10, 4)["cuota"] == 3


def test_limites_validos():
    assert calcular_plan(1, 1) == {"interes": 0, "total": 1, "cuota": 1}
    assert calcular_plan(100_000_000, 48)["interes"] == 72_000_000


@pytest.mark.parametrize("monto", [0, -1, 100_000_001, 10.5, "100", None, True])
def test_monto_invalido(monto):
    with pytest.raises(ValueError, match="monto"):
        calcular_plan(monto, 4)


@pytest.mark.parametrize("cuotas", [0, -1, 49, 3.0, "4", None, True])
def test_cuotas_invalidas(cuotas):
    with pytest.raises(ValueError, match="cuotas"):
        calcular_plan(1_000, cuotas)
