quarto = []

qtd_registros = input("Quantas pessoas no quarto? ")

for I in range(int(qtd_registros)):
    nome = input('Qual e o nome? ')
    cpf =  input("Qual é o cpf? ")

    quarto.append([nome, cpf])

print(quarto)