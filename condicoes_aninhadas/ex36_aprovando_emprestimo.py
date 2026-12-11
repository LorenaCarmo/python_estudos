# programa para aprovar um emprestimo. 
# Perguntar o valor da casa
# Perguntar o salario do comprador
# Perguntar em quantos anos irá pagar
# REGRAS: calcular prestação mensal, nao pode exceder 30% do salario, senão o emprestimo será negado

while True:
    valor_casa = float(input('Qual é o valor do imóvel que deseja comprar? R$').replace(',', '.'))
    salario = float(input('Qual é o valor do seu salário? ').replace(',', '.'))
    anos = int(input('Em quantos anos deseja pagar? '))

    prestacao = valor_casa / (anos * 12)
    limite = salario * 0.30

    if prestacao <= limite:
        print(f'Seu empréstimo está aprovado! Prestação mensal: R${prestacao:.2f}')
    else:
        print(f'Emprestimo negado. O valor da prestação ultrapassa 30% do seu salário')

    resposta = input('Deseja fazer outra simulação? (s/n): ')

    if resposta == 'n':
        break