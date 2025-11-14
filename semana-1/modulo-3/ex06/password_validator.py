# Exercicio 06 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 30/10/2025

import string
# usar string.pontuation

def is_valid_password(password: str ) -> bool :

    if len(password) < 8:
        return False
    
    if len(password) > 16:
        return False
    
    if any(c.isspace() for c in password):
        return False

    if password == password.lower() or password == password.upper():
        return False
    
    tem_especial = any(c in string.punctuation for c in password)
    tem_numero = any(c.isdigit() for c in password)
    tem_letra = any(c.isalpha() for c in password)

    if tem_especial and tem_numero and tem_letra:
        return True

    return False
    

