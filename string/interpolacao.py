nome = "Guilherme"
idade = 28
profissao = "Programador"
linguagem = "Python"

dados = {"nome": nome, "idade": idade, "profissao": profissao, "linguagem": linguagem}

print(f"Olá, me chamo {nome}, tenho {idade} anos e trabalho como {profissao}. Estou aprendendo {linguagem}.")

print("Olá, me chamo {}, tenho {} anos e trabalho como {}. Estou aprendendo {}.".format(nome, idade, profissao, linguagem))
print("Olá, me chamo {0}, tenho {1} anos e trabalho como {2}. Estou aprendendo {3}.".format(nome, idade, profissao, linguagem))
print("Olá, me chamo {n}, tenho {i} anos e trabalho como {p}. Estou aprendendo {l}.".format(n=nome, i=idade, p=profissao, l=linguagem))

print("Olá, me chamo {nome}, tenho {idade} anos e trabalho como {profissao}. Estou aprendendo {linguagem}.".format(**dados))

print("Olá, me chamo %s, tenho %d anos e trabalho como %s. Estou aprendendo %s." % (nome, idade, profissao, linguagem))