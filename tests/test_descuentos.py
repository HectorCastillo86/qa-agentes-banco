import pytest

from pagos.descuentos import calcular_descuento


@pytest.mark.parametrize("monto, esperado", [
    (50_001, 5_000),
    (100_000, 10_000),
    (199_999, 19_999),
])
def test_cliente_frecuente_recibe_diez_por_ciento(monto, esperado):
    assert calcular_descuento(monto, True) == esperado


@pytest.mark.parametrize("monto", [200_000, 200_001, 300_000, 10_000_000])
def test_descuento_maximo_es_veinte_mil(monto):
    assert calcular_descuento(monto, True) == 20_000


@pytest.mark.parametrize("monto", [1, 49_999, 50_000, 50_001, 1_000_000])
def test_cliente_no_frecuente_no_recibe_descuento(monto):
    assert calcular_descuento(monto, False) == 0


@pytest.mark.parametrize("monto", [0, -1, -50_000])
@pytest.mark.parametrize("frecuente", [True, False])
def test_monto_menor_o_igual_a_cero_es_error(monto, frecuente):
    with pytest.raises(ValueError):
        calcular_descuento(monto, frecuente)


def test_cliente_frecuente_bajo_el_umbral_no_recibe_descuento():
    assert calcular_descuento(49_999, True) == 0
