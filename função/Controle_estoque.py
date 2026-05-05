def controla_estoque(nome_produto, categoria,quantidade_atual):

    quantidade_estoque = int(quantidade_atual)

    if nome_produto == '' or categoria == '' or quantidade_atual == '':
        return "Digite todas as informações"
    
    if categoria == 'alimentos' and quantidade_estoque <= 50:
        exibi_mensagem(nome_produto, quantidade_atual)
    elif categoria == 'bebida' and quantidade_estoque <= 75:
        exibi_mensagem(nome_produto, quantidade_atual)
    elif categoria == 'limpeza' and quantidade_estoque <= 30:
        exibi_mensagem(nome_produto, quantidade_atual)


def exibi_mensagem(nome_produto, quantidade_atual):
    print('Solicitar {} à equipe de compras, temos apenas {} em estoque'.format(nome_produto, quantidade_atual))

nome_produto = input("Digite o nome do produto: ")
categoria = input("Digite a categoria: ")
estoque_atual = input("Digite a quantidade atual: ")

estoque = controla_estoque(nome_produto, categoria, estoque_atual)
print(estoque)