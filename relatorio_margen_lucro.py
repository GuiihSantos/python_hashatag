FATURAMENTO_TOTAL = 45000
CUSTOS = 23500

def calcula_lucro(faturamento, custos):
    return faturamento - custos

def calcula_margem(faturamento_liquido, faturamento_total):
    return faturamento_liquido / faturamento_total

lucro = calcula_lucro(FATURAMENTO_TOTAL, CUSTOS)
print(f"O lucro foi de: {lucro:,.2f}")

margem = calcula_margem(lucro,FATURAMENTO_TOTAL)
print(f'A margem de lucro: {margem*100:.2f}%')