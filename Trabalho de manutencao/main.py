import sys
import logica_jogo as logica
import interface as ui

def jogar_partida(j_simbolo, pc_simbolo, primeiro):
    # 1. Inicializa o estado da partida
    tabuleiro = logica.criar_tabuleiro()
    turno_atual = primeiro
    
    ui.exibir_tabuleiro(tabuleiro)

    # 2. Loop da partida em andamento
    while True:
        if turno_atual == 'EU':
            # Turno do Humano
            posicao = ui.obter_jogada_usuario(tabuleiro)
            logica.fazer_jogada(tabuleiro, posicao, j_simbolo)
            turno_atual = 'PC'
        else:
            # Turno do Computador
            ui.simular_pensamento_pc()
            posicao = logica.escolher_jogada_computador(tabuleiro)
            logica.fazer_jogada(tabuleiro, posicao, pc_simbolo)
            print(f'Eu joguei na posição {posicao}!')
            turno_atual = 'EU'

        ui.exibir_tabuleiro(tabuleiro)

        # 3. Verificações de fim de jogo
        vencedor = logica.verificar_vencedor(tabuleiro)
        if vencedor:
            if vencedor == j_simbolo:
                print('VOCÊ GANHOU!\n')
                return 'JOGADOR'
            else:
                print('EU GANHEI!\n')
                return 'PC'

        if logica.tabuleiro_cheio(tabuleiro):
            print('NÓS EMPATAMOS! (DEU VELHA)\n')
            return 'EMPATE'

def main():
    pts_jogador = 0
    pts_pc = 0
    
    ui.exibir_tutorial()

    # Loop para controlar as re-partidas e o placar acumulado
    while True:
        j_simbolo, pc_simbolo = ui.escolher_simbolo()
        primeiro = ui.definir_primeiro()
        
        # Executa a partida e pega o resultado para somar ao placar global
        resultado = jogar_partida(j_simbolo, pc_simbolo, primeiro)
        
        if resultado == 'JOGADOR':
            pts_jogador += 1
        elif resultado == 'PC':
            pts_pc += 1

        ui.exibir_placar(pts_jogador, pts_pc)

        if not ui. deseja_reiniciar():
            print('\nObrigado por jogar! Até a próxima.')
            sys.exit(0)
        
        print('\n' + '='*50 + '\n')

if __name__ == '__main__':
    main()