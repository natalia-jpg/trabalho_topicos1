import os
import sys
import pygame

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from jogo_da_velha import criar_board, faz_movimento, verica_movimento, \
    print_board, verifica_ganhador

from minimax import movimento_ia, movimento_ia_facil, movimento_ia_medio

pygame.mixer.init()
pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()

pygame.font.init()


def draw_board(win, board):
    tamanho = 600 // 3

    for i in range(1, 3):
        pygame.draw.line(win, (0, 0, 0), (0, i * tamanho), (600, i * tamanho), 3)
        pygame.draw.line(win, (0, 0, 0), (i * tamanho, 0), (i * tamanho, 600), 3)

    font = pygame.font.SysFont('comicsans', 100)

    for i in range(3):
        for j in range(3):
            x = j * tamanho
            y = i * tamanho
            text = font.render(board[i][j], True, (0, 0, 0))
            win.blit(text, (x + 75, y + 75))


def redraw_window(win, board, dificuldade):
    win.fill((20, 20, 40))
    draw_board(win, board)

    font = pygame.font.SysFont("Arial", 24)
    texto = font.render(f"Dificuldade: {dificuldade}", True, (255, 255, 255))
    win.blit(texto, (10, 10))


def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")

    board = criar_board()
    jogador = 0
    ganhador = False

    dificuldade = "dificil"
    tamanho = 600 // 3

    clock = pygame.time.Clock()

    while not ganhador:

        jogou = False

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    dificuldade = "facil"
                elif event.key == pygame.K_2:
                    dificuldade = "medio"
                elif event.key == pygame.K_3:
                    dificuldade = "dificil"

            if jogador == 0 and event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                j = pos[0] // tamanho
                i = pos[1] // tamanho
                jogou = True

        if jogador == 0 and jogou:
            if verica_movimento(board, i, j):
                faz_movimento(board, i, j, jogador)
                jogador = 1

        elif jogador == 1:
            if dificuldade == "facil":
                i, j = movimento_ia_facil(board, jogador)
            elif dificuldade == "medio":
                i, j = movimento_ia_medio(board, jogador)
            else:
                i, j = movimento_ia(board, jogador)

            if i is not None and verica_movimento(board, i, j):
                faz_movimento(board, i, j, jogador)
                jogador = 0

        ganhador = verifica_ganhador(board)

        redraw_window(win, board, dificuldade)
        pygame.display.update()
        clock.tick(30)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


main()