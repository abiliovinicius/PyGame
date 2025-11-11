import pygame
import random
import sys

pygame.init()

# Configurações da tela
LARGURA = 400
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Bird Retrô")

# Cores
AZUL = (135, 206, 235)
VERDE = (0, 200, 0)
MARROM = (150, 75, 0)
AMARELO = (255, 255, 0)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# Sons
som_pulo = pygame.mixer.Sound("sons/pulo.wav")
som_ponto = pygame.mixer.Sound("sons/ponto.wav")
som_colisao = pygame.mixer.Sound("sons/colisao.wav")

# Fonte
fonte = pygame.font.Font(None, 50)
fonte_pequena = pygame.font.Font(None, 36)

# FPS
clock = pygame.time.Clock()
FPS = 60

# Configurações do pássaro
bird_x = 100
bird_y = ALTURA // 2
bird_vel_y = 0
gravidade = 0.6
forca_pulo = -10
bird_raio = 15

# Cano
largura_cano = 70
distancia = 200
vel_cano = 5
canos = []

# Pontuação
pontuacao = 0

# Estado do jogo
MENU = "menu"
JOGANDO = "jogando"
GAME_OVER = "game_over"
estado = MENU


def resetar_jogo():
    global bird_y, bird_vel_y, canos, pontuacao
    bird_y = ALTURA // 2
    bird_vel_y = 0
    canos = []
    pontuacao = 0


def criar_cano():
    altura_topo = random.randint(100, 400)
    canos.append({
        "x": LARGURA,
        "topo": altura_topo,
        "base": altura_topo + distancia
    })


def desenhar_bird():
    pygame.draw.circle(tela, AMARELO, (bird_x, int(bird_y)), bird_raio)
    pygame.draw.circle(tela, PRETO, (bird_x, int(bird_y)), bird_raio, 2)


def desenhar_canos():
    for cano in canos:
        pygame.draw.rect(tela, VERDE, (cano["x"], 0, largura_cano, cano["topo"]))
        pygame.draw.rect(tela, MARROM, (cano["x"], 0, largura_cano, cano["topo"]), 3)
        pygame.draw.rect(tela, VERDE, (cano["x"], cano["base"], largura_cano, ALTURA - cano["base"]))
        pygame.draw.rect(tela, MARROM, (cano["x"], cano["base"], largura_cano, ALTURA - cano["base"]), 3)


def colisao():
    for cano in canos:
        if (bird_x + bird_raio > cano["x"] and bird_x - bird_raio < cano["x"] + largura_cano):
            if bird_y - bird_raio < cano["topo"] or bird_y + bird_raio > cano["base"]:
                som_colisao.play()
                return True
    if bird_y + bird_raio >= ALTURA or bird_y - bird_raio <= 0:
        som_colisao.play()
        return True
    return False


# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if estado == MENU:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    resetar_jogo()
                    estado = JOGANDO
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        elif estado == GAME_OVER:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    resetar_jogo()
                    estado = JOGANDO
                elif evento.key == pygame.K_ESCAPE:
                    estado = MENU

        elif estado == JOGANDO:
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                bird_vel_y = forca_pulo
                som_pulo.play()

    # --- MENU ---
    if estado == MENU:
        tela.fill(AZUL)
        texto = fonte.render("FLAPPY RETRÔ", True, PRETO)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 3))
        sub = fonte_pequena.render("Pressione SPACE para jogar", True, PRETO)
        tela.blit(sub, (LARGURA // 2 - sub.get_width() // 2, ALTURA // 2))
        sair = fonte_pequena.render("ESC para sair", True, PRETO)
        tela.blit(sair, (LARGURA // 2 - sair.get_width() // 2, ALTURA // 2 + 40))
        pygame.display.flip()

    # --- JOGANDO ---
    elif estado == JOGANDO:
        bird_vel_y += gravidade
        bird_y += bird_vel_y

        # Criação e movimento dos canos
        if len(canos) == 0 or canos[-1]["x"] < LARGURA - 200:
            criar_cano()

        for cano in canos:
            cano["x"] -= vel_cano

        # Remover canos fora da tela
        if canos[0]["x"] + largura_cano < 0:
            canos.pop(0)
            pontuacao += 1
            som_ponto.play()

        # Colisão
        if colisao():
            estado = GAME_OVER

        # Desenho
        tela.fill(AZUL)
        desenhar_bird()
        desenhar_canos()
        texto = fonte.render(str(pontuacao), True, BRANCO)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 30))
        pygame.display.flip()

    # --- GAME OVER ---
    elif estado == GAME_OVER:
        tela.fill(AZUL)
        texto = fonte.render("GAME OVER", True, PRETO)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 3))
        sub = fonte_pequena.render("Pressione R para reiniciar", True, PRETO)
        tela.blit(sub, (LARGURA // 2 - sub.get_width() // 2, ALTURA // 2))
        sair = fonte_pequena.render("ESC para menu", True, PRETO)
        tela.blit(sair, (LARGURA // 2 - sair.get_width() // 2, ALTURA // 2 + 40))
        pygame.display.flip()

    clock.tick(FPS)
