
def verifica_cpf(cpf):
    cpf_editado = cpf.strip().replace('.','').replace('-','')
    
    if not cpf_editado.isnumeric():
        print("Dígite apenas numeros")
    elif len(cpf_editado) != 11:
        print("Seu cpf precisa ter 11 dígitos")
    else:
        print("CPF: {} cadastrado com sucesso".format(cpf_editado))

# cpf = input('Dígite seu cpf')
# verifica_cpf(cpf)

nome = input("Digite seu nome:")
email = input("Digite seu email:")

def verifica_nome_email(nome, email):
    nome = str(nome)
    email = str(email)

    posicao_a = email.find("@")
    posicao_ponto = email[posicao_a:]

    if nome and email:
        if posicao_a != -1:
            if '.' in posicao_ponto:
                print('{} e {} digitado com sucesso'.format(nome, email))
            else:
                print("Digite um ponto depois do @")
        else:
            print('Porfavor digite um @')
    else:
        print('Nome e email precisa esta preenchido')

verifica_nome_email(nome,email)