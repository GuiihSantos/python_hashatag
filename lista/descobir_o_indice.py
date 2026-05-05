# COMO DESCOBRIR O INDICE DE UM ELEMENTO EM UMA LISTA

produtos = ['celular', 'notebook', 'tablet', 'monitor', 'iphone']
preco = [200, 300, 400, 500,600]
i = produtos.index('tablet') 
# Retorna o indice que encontra o produto Ex.: 1,4
# Retorna ValueError caso não encontre

print(produtos[i])

print(produtos)
# -------------------------------------
# ADICIONAR: .append(item) -> Adiciona ao final da lista

# REMOVER: 
# .pop(indice) -> O número do indice que quer remover / Permitir guardar numa váriavel
# .remove(item) -> O nome do item que quer excluir

# JUNTAR LISTAS
#   .extend(lista2) -> Edita a lista original
#   lista1 + lista2 -> Criar uma lista nova

# ORDENAR LISTA
#   .sort()
# COlocar o reversa = True dentro do parente para ordenar ao contrario
# Utilizar a ordem ASCII, Letra maiuscula vem primeiro que minuscula

# -------------------------------------
# try 
#     tente fazer
# except
#     caso de errado
#     pass -> Caso não queira que faça nada

# ------------------------------------
# TAMANHO DA LISTA: len(lista)

# MAIOR: max(lista)
# MENOR: min(lista)



def produto_mais_vendido ():
    posicao = max(preco)
    i = preco.index(posicao)
    print("O produto mais vendido foi {} de valor {:.2f}R$".format(produtos[i],posicao))

print(produto_mais_vendido())