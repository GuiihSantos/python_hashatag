def personaliza_email(nome_completo):
    
    posicao_primeiro_espaco = nome_completo.find(' ')
    nome = nome_completo[:posicao_primeiro_espaco]
    formata_nome = nome.title()
    return f"Olá, {formata_nome}, seja bem-vindo ao nosso clube!"

nome = personaliza_email('guilherme de jesus santos')
print(nome)