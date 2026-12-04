# Todo metodo tem parenteses no final ()
# Programa que faz o computador pensar em um numero inteiro de 0 a 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador. Mostre mensagem dizendo se o usuário acertou ou errou.

from random import randint # randint: sorteia um nº inteiro aleatório

computador = randint(0, 5)

print('<><><>' * 5)
print('Vou pensar num número de 0 a 5.')
print('<><><>' * 5)
tentativa = int(input('Que número estou pensando? Digite: '))

if tentativa == computador:
    print('Parabéns! Você acertou!')
else:
    print('Você errou!')