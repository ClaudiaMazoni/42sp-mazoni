import pytest
from password_validator import is_valid_password

@pytest.mark.parametrize ("entrada, esperado" , [
        ('Teste@1234567890',True),
        ('Teste@1234', True),
        ('Teste@1', False),
        ('Teste@12345678901',False),
        ('teste@12345',False),
        ('TESTE@12345',False),
        ('TESTE@teste',False),
        ('TESTEteste',False),
        ('Teste@ 1234',False) ]
        )

def test_password(entrada : str, esperado: bool) -> None:
    assert is_valid_password(entrada) == esperado



