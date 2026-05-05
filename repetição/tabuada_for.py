print("Tabuada")
numero = int(input("Digite um número: "))

def tabuada(num):
    for i in range(0,11):
        print(f"{i} x {num} = {i * num}")

tabuada(numero)
