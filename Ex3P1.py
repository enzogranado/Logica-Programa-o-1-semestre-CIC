#Validação de entrada: 
ok = False
while not ok:
    try: 
        n = float(input("Digite o numero de numeros inteiros que sua lista terá: "))
        if n>0:
            ok = True
        else:
            print("Digite um numero válido!!")
    except: 
        print("Você deve digitar um numero inteiro")
cont = 0 
lista = []
while (cont<n):
    numeros = int(input("Adicione os numeros: "))
    lista.append(numeros)
    cont+=1 
lista.sort()
soma = sum(lista)
media = soma/n
print(f"O maior numero da lista {lista} é: \n {lista[-1]} \n o menor elemento é {lista[0]} \n e a soma é {soma}\n ******** \n por fim, a media é {media}")

