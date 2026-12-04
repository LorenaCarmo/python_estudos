# Faça um programa que lê o comprimento de 3 retas, e diga ao usuário se elas podem ou não formar um triângulo.

print('x' * 28)
print('  Analisador de triângulos')
print('x' * 28)

s1 = float(input('Digite o primeiro segmento: '))
s2 = float(input('Digite o segundo segmento: '))
s3 = float(input('Digite o terceiro segmento: '))

if s1 > 0 and s2 > 0 and s3 > 0:
    if s1 < s2 + s3 and s2 < s1 + s3 and s3 < s1 + s2:
        print('Os segmentos formam um triângulo!')
    else:
        print('Os segmentos não formam um triângulo!')
else:
    print('Os segmentos devem ser maiores que zero!')  