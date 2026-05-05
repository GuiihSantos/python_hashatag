custo = 5000
faturamento = 27000
lucro = faturamento - custo
lucro_anterior = 541 - 2389
margem = lucro / faturamento

print('Minha margen de lucro foi de: {:.2%}'.format(margem))
print('Meu lucro desse ano foi de: {:x}R$ e o anterior {:+.2f}R$'.format(lucro, lucro_anterior).replace(',','.'))