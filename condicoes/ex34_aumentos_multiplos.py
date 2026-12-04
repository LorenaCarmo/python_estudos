# faça um programa que pergunte o salário do funcionário e calcule o valor do seu aumento.
# Regra: salario > R$1.250,00 = aumento 10%
# Regra: salario > R$1.250,00 = aumento 15%

salario = float(input('Digite o valor do seu salário: ').replace('.', '').replace(',', '.'))

if salario > 1250:
    aumento = salario * 0.10
else:
    aumento = salario * 0.15

salario_final = salario + aumento

print(f'O valor do seu aumento é de R${aumento:.2f}, e seu novo salário é R${salario_final:.2f}')