import random

def criar_tabuleiro():
    """Retorna um tabuleiro vazio com 9 posições."""
    return [' ' for _ in range(9)]

def jogada_valida(tabuleiro, posicao):
    """Verifica se a posição (1 a 9) está dentro do limite e livre."""
    if posicao < 1 or posicao > 9:
        return False
    # Converte para índice de lista (0 a 8)
    return tabuleiro[posicao - 1] == ' '

def fazer_jogada(tabuleiro, posicao, simbolo):
    """Insere o símbolo na posição desejada (modifica o tabuleiro)."""
    tabuleiro[posicao - 1] = simbolo

def obter_posicoes_livres(tabuleiro):
    """Retorna uma lista com os números das posições que ainda estão vazias."""
    return [i + 1 for i, v in enumerate(tabuleiro) if v == ' ']

def escolher_jogada_computador(tabuleiro):
    """Gera uma jogada aleatória com base nas posições disponíveis."""
    posicoes_livres = obter_posicoes_livres(tabuleiro)
    return random.choice(posicoes_livres) if posicoes_livres else None

def verificar_vencedor(tabuleiro):
    """
    Verifica se há um vencedor.
    Retorna o símbolo vencedor ('X' ou 'O') ou None se não houver vencedor.
    """
    combinacoes_vitoria = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Linhas
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Colunas
        [0, 4, 8], [2, 4, 6]             # Diagonais
    ]
    
    for combo in combinacoes_vitoria:
        if tabuleiro[combo[0]] == tabuleiro[combo[1]] == tabuleiro[combo[2]] != ' ':
            return tabuleiro[combo[0]]
            
    return None

def tabuleiro_cheio(tabuleiro):
    """Retorna True se todas as posições foram preenchidas (Empate)."""
    return ' ' not in tabuleiro