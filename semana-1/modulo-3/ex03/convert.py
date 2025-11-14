# Exercicio 03 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 29/10/2025

import sys
 
if __name__ == '__main__':
    # converte a entrada em float mas validando se é realmente conversivel
    try:
        print(float(sys.argv[1]))
    except ValueError:
        print("conversion impossible")
    except Exception as err:
        exception_name = type(err).__name__
        print(f'Erro inesperado: {exception_name}')