def controla_estoque(nome_produto, categoria,quantidade_atual):

    if not nome_produto or not categoria or not quantidade_atual:
        return "Digite todas as informações"
    
    try:
        quantidade_estoque = int(quantidade_atual)
    except ValueError:
        return 'Por favor digite um número'

    produto_limite = {
        'alimentos': 50,
        'bebida': 75,
        'limpeza': 30
    }

    if categoria in produto_limite and quantidade_estoque < produto_limite[categoria]:
        exibi_mensagem(nome_produto, quantidade_atual)
    

def exibi_mensagem(nome_produto, quantidade_atual):
    print('Solicitar {} à equipe de compras, temos apenas {} em estoque'.format(nome_produto, quantidade_atual))

nome_produto = input("Digite o nome do produto: ")
categoria = input("Digite a categoria: ")
estoque_atual = input("Digite a quantidade atual: ")

estoque = controla_estoque(nome_produto, categoria, estoque_atual)
print(estoque)