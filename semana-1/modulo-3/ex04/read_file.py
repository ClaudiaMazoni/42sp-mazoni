# Exercicio 04 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 29/10/2025

import sys
 
if __name__ == '__main__':
    
    # obtendo o nome do arquivo mas validando se foi informado
    arquivo: str = ""
    
    if len(sys.argv) > 1:
        arquivo = sys.argv[1]

    # abertura de uma arquivo
  
    try:
        with open(arquivo,'r',encoding='utf-8') as f:
            dados = f.read()
            print(dados)
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado")
    except IsADirectoryError:
        print("Erro: O argumento enviado é um diretório")
    except Exception as e:
        exception_name = type(e).__name__
        print(f'Erro inesperado: {exception_name}')