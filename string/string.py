curso = 'pYtHon'

print("transformando a string".center(50, "-"), end='\n')

print(curso.upper())  # PYTHON
print(curso.lower())  # python
print(curso.title())  # Python

print("Removendo espaços em branco".center(50, "-"), end='\n')
curso = '   .pYtHon.  .'

print(curso.strip())  # remove os espaços em branco do início e do fim da string
print(curso.lstrip())  # remove os espaços em branco do início da string
print(curso.rstrip())  # remove os espaços em branco do fim da string

print('')

print(curso.center(20, '-'))  # centraliza a string em um campo de 20 caracteres
print(".".join(curso))  # junta os caracteres da string com um ponto entre eles


print(curso.rfind('o'))  # retorna a posição da última ocorrência do caractere 'o'

print('Verificando se a string é alfanumérica, alfabética ou composta por dígitos'.center(50, "-"), end='\n')

print(curso.isalnum())  # verifica se a string é alfanumérica (contém apenas letras e números)
print(curso.isalpha())  # verifica se a string é alfabética (contém apenas letras)
print(curso.isdigit())  # verifica se a string é composta apenas por dígitos

print('      ')


