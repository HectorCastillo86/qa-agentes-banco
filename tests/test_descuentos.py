import pytest

from pagos.descuentos import calcular_descuento


@pytest.mark.parametrize("monto, esperado", [
    (50_001, 5_000),
    (100_000, 10_000),
    (200_000, 20_000),
])
def test_cliente_frecuente_recibe_diez_por_ciento(monto, esperado):
    assert calcular_descuento(monto, True) == esperado


@pytest.mark.parametrize("monto, esperado", [
    (200_001, 20_000),
    (1_000_000, 20_000),
])
def test_descuento_no_supera_el_tope(monto, esperado):
    assert calcular_descuento(monto, True) == esperado


def test_monto_bajo_el_umbral_no_tiene_descuento():
    assert calcular_descuento(49_999, True) == 0


@pytest.mark.parametrize("monto", [1, 50_000, 500_000])
def test_cliente_no_frecuente_no_recibe_descuento(monto):
    assert calcular_descuento(monto, False) == 0


@pytest.mark.parametrize("monto", [0, -1, -50_000])
def test_monto_menor_o_igual_a_cero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_descuento(monto, True)


@pytest.mark.parametrize("monto", [True, 100.5, "100"])
def test_monto_que_no_es_entero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_descuento(monto, False)
