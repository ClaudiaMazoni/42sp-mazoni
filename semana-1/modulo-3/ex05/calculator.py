# Exercicio 05 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 30/10/2025

from typing import Any

def add(number1: float, number2: float ) -> float :

    try:
       return number1 + number2

    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')
        return 0.0



def subtract(number1: float, number2: float ) -> float:

    try:
        return number1 - number2
    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')
        return 0.0


def multiply(number1: float, number2: float ) -> float:

    try:
        return number1 * number2
    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')
        return 0.0



def divide(number1: float, number2: float ) -> float:

    if number2 == 0:
       raise ValueError("Cannot divide by zero")

    try:
        return number1 / number2
    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')
        return 0.0

def power(base: int, expoente: int ) -> Any:
    
    try:
        return float(base**expoente)
    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')
        return 0.0

    return 0.0       
 