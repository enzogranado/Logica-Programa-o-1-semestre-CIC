from random import randint
a = True
while(a):
    print('****MENU****\n 1- Pedra\n 2- Papel\n 3- Tesoura\n 4- Sair')
    escolha_jog = int(input(' '))
    escolha_comput = randint(1,3)
    
    match escolha_jog:
        case 1:
            print("Jogador escolheu Pedra")
        case 2: 
            print("Jogador escolheu Papel")
        case 3: 
            print("Jogador escolheu Tesoura")
        case 4: 
            print("Obrigado por Jogar!")
            a = False
            break 
            
    match escolha_comput:
        case 1:
            print("Computador escolheu Pedra")
        case 2: 
            print("Computador escolheu Papel")
        case 3: 
            print("Computador escolheu Tesoura")
            
                
    if escolha_jog == escolha_comput:
        print('Empate!')
    elif escolha_jog == 1 and escolha_comput == 3:
        print("Ganhou!")
    elif escolha_jog == 2 and escolha_comput == 1:
        print("Ganhou!")
    elif escolha_jog == 3 and escolha_comput == 2:
        print("Ganhou!")
    else:
        print("Perdeu!")
