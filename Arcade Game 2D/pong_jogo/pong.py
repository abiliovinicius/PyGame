import pygame
import random
import sys

# Inicializa o pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Pong Retrô - PyGame")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# FPS
clock = pygame.time.Clock()
FPS = 60

# Sons
sons = [
    pygame.mixer.Sound("sons/4391__noisecollector__pongblipf5.wav"),
    pygame.mixer.Sound("sons/4390__noisecollector__pongblipf4.wav"),
    pygame.mixer.Sound("sons/4388__noisecollector__pongblipe5.wav"),
    pygame.mixer.Sound("sons/4379__noisecollector__pongblipg5.wav"),
    pygame.mixer.Sound("sons/4365__noisecollector__pongblipa5.wav"),
]

# Função para tocar um som aleatório
def som_rebote():
    random.choice(sons).play()

# Fonte
fonte_grande = pygame.font.Font(None, 74)
fonte_media = pygame.font.Font(None, 50)
fonte_pequena = pygame.font.Font(None, 36)

# Estados do jogo
MENU = "menu"
JOGANDO = "jogando"
GAME_OVER = "game_over"
estado = MENU

# Configuração das raquetes e bola
def resetar_jogo():
    global raquete_esq, raquete_dir, bola, vel_bola_x, vel_bola_y
    global pontuacao_esq, pontuacao_dir

    raquete_largura = 15
    raquete_altura = 90
    raquete_esq = pygame.Rect(50, ALTURA // 2 - raquete_altura // 2, raquete_largura, raquete_altura)
    raquete_dir = pygame.Rect(LARGURA - 50 - raquete_largura, ALTURA // 2 - raquete_altura // 2, raquete_largura, raquete_altura)

    bola = pygame.Rect(LARGURA // 2 - 10, ALTURA // 2 - 10, 20, 20)
    vel_bola_x = 6 * random.choice((1, -1))
    vel_bola_y = 6 * random.choice((1, -1))

    pontuacao_esq = 0
    pontuacao_dir = 0

resetar_jogo()

vel_raquete = 6

def desenhar_texto(texto, fonte, cor, x, y, centralizado=True):
    superficie = fonte.render(texto, True, cor)
    rect = superficie.get_rect(center=(x, y)) if centralizado else superficie.get_rect(topleft=(x, y))
    tela.blit(superficie, rect)

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # MENU
        if estado == MENU:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    resetar_jogo()
                    estado = JOGANDO
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        # GAME OVER
        elif estado == GAME_OVER:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    resetar_jogo()
                    estado = JOGANDO
                elif evento.key == pygame.K_ESCAPE:
                    estado = MENU

    # --- MENU ---
    if estado == MENU:
        tela.fill(PRETO)
        desenhar_texto("PONG RETRÔ", fonte_grande, BRANCO, LARGURA // 2, ALTURA // 3)
        desenhar_texto("Pressione ENTER para jogar", fonte_media, BRANCO, LARGURA // 2, ALTURA // 2)
        desenhar_texto("Pressione ESC para sair", fonte_pequena, BRANCO, LARGURA // 2, ALTURA // 2 + 60)
        pygame.display.flip()

    # --- JOGANDO ---
    elif estado == JOGANDO:
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_w] and raquete_esq.top > 0:
            raquete_esq.y -= vel_raquete
        if teclas[pygame.K_s] and raquete_esq.bottom < ALTURA:
            raquete_esq.y += vel_raquete
        if teclas[pygame.K_UP] and raquete_dir.top > 0:
            raquete_dir.y -= vel_raquete
        if teclas[pygame.K_DOWN] and raquete_dir.bottom < ALTURA:
            raquete_dir.y += vel_raquete

        bola.x += vel_bola_x
        bola.y += vel_bola_y

        # Colisão com topo e base
        if bola.top <= 0 or bola.bottom >= ALTURA:
            vel_bola_y *= -1
            som_rebote()

        # Colisão com raquetes
        if bola.colliderect(raquete_esq) or bola.colliderect(raquete_dir):
            vel_bola_x *= -1
            som_rebote()

        # Pontuação
        if bola.left <= 0:
            pontuacao_dir += 1
            som_rebote()
            bola.center = (LARGURA // 2, ALTURA // 2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        if bola.right >= LARGURA:
            pontuacao_esq += 1
            som_rebote()
            bola.center = (LARGURA // 2, ALTURA // 2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        # Fim do jogo: quem fizer 5 pontos vence
        if pontuacao_esq == 5 or pontuacao_dir == 5:
            estado = GAME_OVER

        # Desenhar
        tela.fill(PRETO)
        pygame.draw.rect(tela, BRANCO, raquete_esq)
        pygame.draw.rect(tela, BRANCO, raquete_dir)
        pygame.draw.ellipse(tela, BRANCO, bola)
        pygame.draw.aaline(tela, BRANCO, (LARGURA // 2, 0), (LARGURA // 2, ALTURA))

        texto = fonte_media.render(f"{pontuacao_esq}   {pontuacao_dir}", True, BRANCO)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 20))
        pygame.display.flip()

    # --- GAME OVER ---
    elif estado == GAME_OVER:
        tela.fill(PRETO)
        vencedor = "Jogador 1" if pontuacao_esq > pontuacao_dir else "Jogador 2"
        desenhar_texto(f"{vencedor} venceu!", fonte_grande, BRANCO, LARGURA // 2, ALTURA // 3)
        desenhar_texto("Pressione R para jogar novamente", fonte_pequena, BRANCO, LARGURA // 2, ALTURA // 2)
        desenhar_texto("Pressione ESC para voltar ao menu", fonte_pequena, BRANCO, LARGURA // 2, ALTURA // 2 + 40)
        pygame.display.flip()

    clock.tick(FPS)
