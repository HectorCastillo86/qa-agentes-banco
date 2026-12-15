import pytest

from pagos.descuentos import calcular_descuento


@pytest.mark.parametrize("monto, esperado", [
    (60_000, 6_000),
    (55_555, 5_555),
    (200_000, 20_000),
])
def test_cliente_frecuente_recibe_diez_por_ciento(monto, esperado):
    assert calcular_descuento(monto, frecuente=True) == esperado


@pytest.mark.parametrize("monto", [300_000, 1_000_000])
def test_descuento_frecuente_se_limita_a_20000_pesos(monto):
    assert calcular_descuento(monto, frecuente=True) == 20_000


@pytest.mark.parametrize("monto", [1_000, 60_000, 500_000])
def test_cliente_no_frecuente_no_recibe_descuento(monto):
    assert calcular_descuento(monto, frecuente=False) == 0


@pytest.mark.parametrize("monto", [0, -1, -50_000])
def test_monto_menor_o_igual_a_cero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_descuento(monto, frecuente=True)
