def extrai_username(email_corporativo):

    posicao_final= email_corporativo.find('@')
    username = email_corporativo[:posicao_final]
    return username

username = extrai_username('beatriz.oliveira@group.com')
print(username)

