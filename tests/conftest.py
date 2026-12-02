# Garantiza que cada prueba se ejecute con RegistroCentral.
import pytest
from sistema_rural.registro import RegistroCentral


@pytest.fixture(autouse=True)
def registro_limpio():
    #Reinicia RegistroCentral antes de cada prueba.
    return RegistroCentral.reiniciar()
