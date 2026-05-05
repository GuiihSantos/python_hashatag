FATURAMENTO_TOTAL = 15000
CUSTOS_FIXOS = 5000
IMPOSTOS = 0.15

lucro_bruto = (FATURAMENTO_TOTAL - CUSTOS_FIXOS)
imposto = lucro_bruto * IMPOSTOS
lucro_total = lucro_bruto - imposto
margen_lucro = lucro_total / FATURAMENTO_TOTAL

meta_atingida = True if margen_lucro > 0.30 else False

print(f'Faturamento ínicial: {FATURAMENTO_TOTAL:,.2F}')
print(f'O faturamento líquido: {lucro_total}')
print(f'Margen: {margen_lucro*100:.2f}%')


if meta_atingida:
    print("A meta foi batida")
else:
    print("A meta não bateu")

