'''Crie um programa que funcione como um sistema simples de boletim escolar. Ele deve fazer o seguinte:

Regras:
Perguntar quantos alunos serão cadastrados.

Para cada aluno:

Pedir o nome do aluno.

Pedir 3 notas.

Calcular a média das 3 notas.

Determinar se o aluno está Aprovado (média ≥ 7), Recuperação (média entre 5 e 6.9) ou Reprovado (média < 5).

Ao final, imprimir um relatório geral com nome, notas, média e situação de cada aluno.'''



def cadastro():
    quantidade_alunos = int(input("Quantos alunos serão cadastrados?: "))
    nomes=[]
    notas=[]
    cont = 0
    for i in range(quantidade_alunos):
        nome = input("Digite o nome do aluno: ")
        nomes.append(nome)
        for x in range(quantidade_alunos):
            while cont<3:
                nota = float(input(f"Digite a nota {x+1} "))
                notas.append(nota)
                cont+=1
    return nomes , notas

print(cadastro())

