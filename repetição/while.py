def par_ou_impar():
    
    situacao = True

    while situacao:
        numero = int(input("Digite um numero par: "))

        if(numero % 2 == 0):
            print(f"{numero} é par")
            situacao = False
        else:
            print("O número dígitado nao é par, tente novamente: ")
            situacao = True
            
        
par_ou_impar()
