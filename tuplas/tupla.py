vendas = ('Guilherme', '25/02/2005', 2000, 'Automatizador')

# Acessando
nome = vendas[0]

# unpacking -> precisa da uma variavel para todas os valores da tupla 
nome, data_contratacao, salario, cargo = vendas

# Lista de tuplas

vendas= [
    ('Guilherme', '25/02/2005', 2000, 'Automatizador', 10),
    ('Gustavo', '15/07/2015', 1300, 'Babadeiro', 100)
]

for vendas in vendas:
    nome, data_contratacao, salario, cargo, aumento = vendas
    faturamento = salario + aumento
    print('{} teve um aumento de {} e o salario foi para {}.'.format(nome, aumento, faturamento))

# outra maneira

for nome, data_contratacao, salario, cargo, aumento in vendas:
    faturamento = salario + aumento
    print('{} teve um aumento de {} e o salario foi para {}.'.format(nome, aumento, faturamento))