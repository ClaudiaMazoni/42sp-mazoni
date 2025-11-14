# Exercicio 02 do modulo 03 - Imersão em Python
# Autor : Claudia Mazoni
# Data: 29/10/2025


# função que retorna a media de uma turma
def average(turma: dict[str,int]) -> float:

    if len(turma) > 0:
        return sum(turma.values())/len(turma.items())
    else:
        return 0.0

# retirar o codigo abaixo antes de comitar    
if __name__ == '__main__':
    turma1 = {"marine": 18,
               "jean": 15,
               "coline": 8,
               "luc": 9}
    print(f'Average for class 3B: {average(turma1)}.')
    turma2 = {"marine": 17,
               "jean": 15,
               "coline": 8,
               "luc": 13}
    print(f'Average for class 3C: {average(turma2)}.')
    turma3 = {}
    print(f'Average for class 3D: {average(turma3)}.')


   
    
    