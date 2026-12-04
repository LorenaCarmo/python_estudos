# Faça um programa que leia 3 numeros e diga qual é o maior e o menor dentre eles.

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))

if n1 > n2 and n1 > n3:
    maior = n1
elif n2 > n1 and n2 > n3:
    maior = n2
else:
    maior = n3

if n1 < n2 and n1 < n3:
    menor = n1
elif n2 < n1 and n2 < n3:
    menor = n2
else:
    menor = n3

print(f'O maior número digitado foi {maior}, e o menor foi {menor}.')


'''

Uma solução mais enxuta e simples:

maior = max(n1, n2, n3)
menor = min(n1, n2, n3)

'''