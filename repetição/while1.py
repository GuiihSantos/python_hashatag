# Quando não sabe a quantidade de repetição, ou precisa executar ate uma condição ser verdadeira

# while condição:
#     codigo...

produto = input('Digite o protudo: ')
quantidade = input('Digite a quantidade: ')

lista_vendas = []

while quantidade != '' or produto !='':
    lista_vendas.append([produto,quantidade])
    produto = input('Digite o protudo: ')
    quantidade = input('Digite a quantidade: ')

print(lista_vendas)