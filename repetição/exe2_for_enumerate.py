produtos = ['computador', 'celular', 'tablet', 'monitor', 'teclado']
vendas2019 = [14783, 15890, 13200, 14500, 16000]
vendas2020 = [16000, 1000, 18000, 2000, 2000]

for i, produto in enumerate(produtos):
    venda19 = vendas2019[i]
    venda20 = vendas2020[i]

    if venda19 > venda20:
        crecimento = (venda19 - venda20) / venda19
        print('Produto: {} vendas 2019: {} vendas 2020: {} acrescimo de {:.2%}'.format(produto, venda19, venda20, crecimento))