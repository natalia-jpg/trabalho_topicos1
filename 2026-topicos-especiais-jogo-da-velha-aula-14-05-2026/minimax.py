import random
from jogo_da_velha import branco, token, verifica_ganhador

score = {
    "EMPATE": 0,
    "X": 1,
    "O": -1
}

def get_posicoes(board):
    posicoes = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == branco:
                posicoes.append([i, j])
    return posicoes


# =========================
# IA FÁCIL (ALEATÓRIA)
# =========================
def movimento_ia_facil(board, jogador):
    posicoes = get_posicoes(board)
    if not posicoes:
        return None, None
    return random.choice(posicoes)


# =========================
# IA MÉDIA (50% random / 50% perfeita)
# =========================
def movimento_ia_medio(board, jogador):
    if random.random() < 0.5:
        return movimento_ia(board, jogador)
    return movimento_ia_facil(board, jogador)


# =========================
# IA DIFÍCIL (MINIMAX)
# =========================
def movimento_ia(board, jogador):
    possibilidades = get_posicoes(board)
    melhor_valor = None
    melhor_movimento = None

    for i, j in possibilidades:
        board[i][j] = token[jogador]
        valor = minimax(board, jogador)
        board[i][j] = branco

        if melhor_valor is None:
            melhor_valor = valor
            melhor_movimento = (i, j)
        elif jogador == 0 and valor > melhor_valor:
            melhor_valor = valor
            melhor_movimento = (i, j)
        elif jogador == 1 and valor < melhor_valor:
            melhor_valor = valor
            melhor_movimento = (i, j)

    return melhor_movimento


def minimax(board, jogador):
    ganhador = verifica_ganhador(board)
    if ganhador:
        return score[ganhador]

    jogador = (jogador + 1) % 2
    possibilidades = get_posicoes(board)

    melhor_valor = None

    for i, j in possibilidades:
        board[i][j] = token[jogador]
        valor = minimax(board, jogador)
        board[i][j] = branco

        if melhor_valor is None:
            melhor_valor = valor
        elif jogador == 0 and valor > melhor_valor:
            melhor_valor = valor
        elif jogador == 1 and valor < melhor_valor:
            melhor_valor = valor

    return melhor_valor