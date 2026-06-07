from time import sleep

def exibir_tutorial():
    tabuleiro_inicial = '''
--- COMO JOGAR ---

Quando for sua vez, digite o número correspondente à posição no tabuleiro.
Exemplo: centro = 5

     |     |     
  1  |  2  |  3  
_____|_____|_____
     |     |     
  4  |  5  |  6  
_____|_____|_____
     |     |     
  7  |  8  |  9  
     |     |     
    '''
    print(tabuleiro_inicial)

def exibir_tabuleiro(tabuleiro):
    tabuleiro_formatado = f'''
     |     |   
  {tabuleiro[0]}  |  {tabuleiro[1]}  |  {tabuleiro[2]}
_____|_____|_____
     |     |
  {tabuleiro[3]}  |  {tabuleiro[4]}  |  {tabuleiro[5]}
_____|_____|_____
     |     |
  {tabuleiro[6]}  |  {tabuleiro[7]}  |  {tabuleiro[8]}
     |     |
    '''
    print(tabuleiro_formatado)

def escolher_simbolo():
    while True:
        simbolo = input('Você quer ser o X (xis) ou a O (bola)? ').strip().upper()
        if simbolo in ('X', 'O'):
            if simbolo == 'O':
                print('\nEntão eu fico com o X.')
                return 'O', 'X'
            else:
                print('\nEntão eu fico com a O.')
                return 'X', 'O'
        print('\nEscolha inválida! Digite X ou O.\n')

def definir_primeiro():
    while True:
        primeiro = input('Quem joga primeiro? (Digite EU ou PC): ').strip().upper()
        if primeiro in ('EU', 'PC'):
            if primeiro == 'EU':
                print('\nEntão você joga primeiro.\n')
            else:
                print('\nEntão eu jogo primeiro.\n')
            return primeiro
        print('\nEscolha inválida! Digite EU ou PC.\n')

def obter_jogada_usuario(tabuleiro):
    from logica_jogo import jogada_valida
    while True:
        try:
            posicao = int(input('Digite a posição da sua jogada (1 a 9): '))
            if jogada_valida(tabuleiro, posicao):
                return posicao
            else:
                print('\nPosição inválida ou já ocupada! Tente novamente.\n')
        except ValueError:
            print('\nValor inválido! Digite um número inteiro entre 1 a 9.\n')

def simular_pensamento_pc():
    print('Deixe-me pensar na minha jogada...')
    sleep(1.2)

def exibir_placar(pts_jogador, pts_pc):
    print('\n-------- PLACAR --------')
    print(f'Você: {pts_jogador} | Computador: {pts_pc}')
    print('------------------------\n')

def deseja_reiniciar():
    while True:
        reiniciar = input('Quer jogar de novo? (S/N): ').strip().lower()
        if reiniciar in ('s', 'n'):
            return reiniciar == 's'
        print('\nResposta inválida! Digite S para Sim ou N para Não.\n')