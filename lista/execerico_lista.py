meses = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
vendas_1semestre = [1000, 1500, 1200, 1300, 1100, 1400]
vendas_2semestre = [400, 1700, 1800, 1900, 2400, 2100]

vendas_ano = vendas_1semestre + vendas_2semestre

maior_venda = max(vendas_ano) # 2100
menor_venda = min(vendas_ano) # 1000
i_maior_venda = vendas_ano.index(maior_venda) # 11
i_menor_venda = vendas_ano.index(menor_venda) # 0

faturamento = sum(vendas_ano)
percentual_maior_mes = maior_venda / faturamento

print('O melhor mês do ano foi {} com {} vendas'.format(meses[i_maior_venda], maior_venda))
print("O pior mês do ano foi {} com {} vendas".format(meses[i_menor_venda], menor_venda))
print("O faturamento total foi de: {:,.2f}R$ e {} representa {:.2%} do faturamento".format(faturamento,meses[i_maior_venda],percentual_maior_mes))


vendas_ano.sort(reverse=True)
top3 = [vendas_ano.pop(),vendas_ano.pop(),vendas_ano.pop()]
print(top3)

