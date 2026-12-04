'''
Faça um programa que pergunte um ano para analisar se ele é bissexto ou não
'''

while True:
    
    ano = int(input("Digite um ano para saber se ele é bissexto: "))

    if ano % 4 == 0:
        print(f'Sim! O ano {ano} é um ano bissexto.')
    else:
        print(f'Não! O ano {ano} não é um ano bissexto.')

    continuar = input('Deseja analisar outro ano? (s/n): ').lower()

    if continuar == 'n':
        print('Encerrando o programa...')
        break