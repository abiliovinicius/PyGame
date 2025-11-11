import pygame
import random
import sys

# Inicializa o pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Retrô - PyGame")

# Cores
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
PRETO = (0, 0, 0)

# Sons
som_comer = pygame.mixer.Sound("sons/eat.wav")
som_morte = pygame.mixer.Sound("sons/dead.wav")

# Fonte
fonte = pygame.font.Font(None, 50)
clock = pygame.time.Clock()

# Tamanho dos blocos
TAMANHO_BLOCO = 20
VEL_INICIAL = 10


def desenhar_cobra(tela, cor, lista_cobra):
    for bloco in lista_cobra:
        pygame.draw.rect(tela, cor, [bloco[0], bloco[1], TAMANHO_BLOCO, TAMANHO_BLOCO])


def mensagem(texto, cor, tamanho, y_offset=0):
    fonte_msg = pygame.font.Font(None, tamanho)
    msg = fonte_msg.render(texto, True, cor)
    tela.blit(msg, (LARGURA / 2 - msg.get_width() / 2, ALTURA / 2 - msg.get_height() / 2 + y_offset))


def jogo():
    x = LARGURA / 2
    y = ALTURA / 2

    x_mudanca = TAMANHO_BLOCO
    y_mudanca = 0

    lista_cobra = []
    comprimento_cobra = 1
    pontos = 0

    comida_x = round(random.randrange(0, LARGURA - TAMANHO_BLOCO) / 20.0) * 20.0
    comida_y = round(random.randrange(0, ALTURA - TAMANHO_BLOCO) / 20.0) * 20.0

    velocidade = VEL_INICIAL
    game_over = False

    while True:
        while game_over:
            tela.fill(PRETO)
            mensagem("GAME OVER", VERMELHO, 80, -50)
            mensagem(f"Pontuação: {pontos}", BRANCO, 50, 30)
            mensagem("Pressione R para Reiniciar ou ESC para Sair", BRANCO, 35, 100)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_r:
                        jogo()
                    if evento.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and x_mudanca == 0:
                    x_mudanca = -TAMANHO_BLOCO
                    y_mudanca = 0
                elif evento.key == pygame.K_RIGHT and x_mudanca == 0:
                    x_mudanca = TAMANHO_BLOCO
                    y_mudanca = 0
                elif evento.key == pygame.K_UP and y_mudanca == 0:
                    y_mudanca = -TAMANHO_BLOCO
                    x_mudanca = 0
                elif evento.key == pygame.K_DOWN and y_mudanca == 0:
                    y_mudanca = TAMANHO_BLOCO
                    x_mudanca = 0

        x += x_mudanca
        y += y_mudanca

        # Colisão com bordas
        if x >= LARGURA or x < 0 or y >= ALTURA or y < 0:
            som_morte.play()
            game_over = True

        tela.fill(PRETO)
        pygame.draw.rect(tela, VERMELHO, [comida_x, comida_y, TAMANHO_BLOCO, TAMANHO_BLOCO])

        corpo_cobra = []
        corpo_cobra.append(x)
        corpo_cobra.append(y)
        lista_cobra.append(corpo_cobra)
        if len(lista_cobra) > comprimento_cobra:
            del lista_cobra[0]

        # Colisão com o próprio corpo
        for bloco in lista_cobra[:-1]:
            if bloco == corpo_cobra:
                som_morte.play()
                game_over = True

        desenhar_cobra(tela, VERDE, lista_cobra)
        texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(texto_pontos, (10, 10))

        pygame.display.update()

        # Comer comida
        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, LARGURA - TAMANHO_BLOCO) / 20.0) * 20.0
            comida_y = round(random.randrange(0, ALTURA - TAMANHO_BLOCO) / 20.0) * 20.0
            comprimento_cobra += 1
            pontos += 1
            som_comer.play()
            velocidade += 0.2

        clock.tick(velocidade)


def menu_inicial():
    while True:
        tela.fill(PRETO)
        mensagem("SNAKE RETRÔ", VERDE, 80, -50)
        mensagem("Pressione ENTER para começar", BRANCO, 40, 40)
        mensagem("Pressione ESC para sair", BRANCO, 35, 100)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    jogo()
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


menu_inicial()
