ok = False
while not ok: 
    try: 
        n = float(input("Digite um numero positivo: "))
        if n > 0: 
            ok = True 
        else: 
            print("O número não é positivo!!")

    except: 
        print("Digite um numero válido!!")
numeros = []
for i in range(0, int(n)+1, 2):               
    numeros.append(i)
print(numeros)
c = 0
while c < n:
    c+=2
    print (c)
 



 # Exercício 02
# log(x) é o logaritimo natural 
from math import log
ok = False
while not ok: 
    try:
        n = float(input("Digite um numero positivo: "))
        if n > 0:
            ok = True 
        else: 
            print("Erros, o numero deve ser positivo!")
    except: 
        print("Você deve digitar um numero positivo")
# Tornando n um número inteiro
n =  int(n)
x = 2
S = log(x)
#Calculo da nota: 
for i in range(1, n+1,):
    S += n**i/i

# Saída de dados
print(f"\no valor da serie é: {S:.2f}")

