# Exercicio 01 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 29/10/2025

# função que retorna nome e sobrenome com a primeira letra em maiuscula
def format_names(pessoas: dict[str,str]) -> list[str]:

    """Função que le uma variavel do tipo dicionario (nome e sobrenome)
    e retorna uma lista com os nomes+sobrenomes"""

    nomes_formatados = [] # inicializa a lista"

    # varre o dicionario formatando os nomes em lista
    for pessoa in pessoas.items():
        nomes_formatados.append(f'{pessoa[0].capitalize()} {pessoa[1].capitalize()}')

    return nomes_formatados

# retirar o codigo abaixo antes de comitar    
if __name__ == '__main__':
    pessoas = {"jean": "valjean",
               "grace": "hooper",
               "xavier": "niel",
               "fifi": "fiout"}
    print(format_names(pessoas))
   
    
    