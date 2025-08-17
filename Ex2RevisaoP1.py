import random
n = int(input("Digite o tamanho da lista: "))
lista = []

for i in range(0,n+1):
    numero_aleatorio = random.randint(0,50)
    lista.append(numero_aleatorio)
print (lista) 
numero_encontrar = int(input("Digite um numero na lista que deverá ser encontrado: "))
for numero in range(len(lista)):
    if lista[numero] == numero_encontrar:
        print(f"O numero {numero_encontrar} esta na lista na posição {numero}")
    else:
        print("O numero digitado não esta na lista, sinto muito ")