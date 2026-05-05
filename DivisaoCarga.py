qtd_caixa = int(1250)
caixa_suportada_por_caminhao = int(12)
qtd_caminhoes = qtd_caixa // caixa_suportada_por_caminhao

print("Serão necessarios ", qtd_caminhoes, " caminhões")
print("Sobrarão ", qtd_caixa % caixa_suportada_por_caminhao, " caixas")
