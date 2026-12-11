# exercicio para demonstrar estrutura condicional COMPOSTA

nome = input('Qual seu nome? ').capitalize() # capitalize transforma a entrada sempre no formato primeira maiuscula

if nome == 'Lorena':
    print(f'Que nome bonito, {nome}.')
elif nome == 'Pedro' or 'João' or 'Maria':
    print(f'Seu nome é bem popular no Brasil.')
elif nome in 'Ana Cláuda Jéssica Camila':
    print(f'É um belo nome feminino')
else:
    print(f'Seu nome é bem normal.')

print(f'Tenha um excelente dia, {nome}!')