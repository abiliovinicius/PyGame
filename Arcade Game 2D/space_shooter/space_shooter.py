import pygame
import random
import sys

# Inicializa o pygame
pygame.init()

# Configurações da tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Space Shooter - PyGame")

# Cores
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
PRETO = (0, 0, 0)

# Sons
som_tiro = pygame.mixer.Sound("sons/tiro.wav")
som_explosao = pygame.mixer.Sound("sons/explosao.wav")

# Fonte
fonte = pygame.font.Font(None, 40)
clock = pygame.time.Clock()

# Jogador
nave_img = pygame.image.load("imagens/nave.png")
nave_img = pygame.transform.scale(nave_img, (60, 60))
nave_x = LARGURA // 2 - 30
nave_y = ALTURA - 80
vel_nave = 8

# Tiro
tiros = []
vel_tiro = 10

# Inimigos
inimigo_img = pygame.image.load("imagens/inimigo.png")
inimigo_img = pygame.transform.scale(inimigo_img, (50, 50))
inimigos = []
vel_inimigo = 4
spawn_rate = 25  # quanto menor, mais inimigos

# Pontuação
pontos = 0


def desenhar_texto(texto, cor, tamanho, y_offset=0):
    fonte_msg = pygame.font.Font(None, tamanho)
    msg = fonte_msg.render(texto, True, cor)
    tela.blit(msg, (LARGURA / 2 - msg.get_width() / 2, ALTURA / 2 - msg.get_height() / 2 + y_offset))


def jogo():
    global nave_x, nave_y, tiros, inimigos, pontos

    nave_x = LARGURA // 2 - 30
    nave_y = ALTURA - 80
    tiros = []
    inimigos = []
    pontos = 0

    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    tiros.append(pygame.Rect(nave_x + 25, nave_y, 5, 15))
                    som_tiro.play()

        # Movimento da nave
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and nave_x > 0:
            nave_x -= vel_nave
        if teclas[pygame.K_RIGHT] and nave_x < LARGURA - 60:
            nave_x += vel_nave

        # Movimento dos tiros
        for tiro in tiros[:]:
            tiro.y -= vel_tiro
            if tiro.y < 0:
                tiros.remove(tiro)

        # Geração de inimigos
        if random.randint(1, spawn_rate) == 1:
            x_inimigo = random.randint(0, LARGURA - 50)
            inimigos.append(pygame.Rect(x_inimigo, -50, 50, 50))

        # Movimento dos inimigos
        for inimigo in inimigos[:]:
            inimigo.y += vel_inimigo
            if inimigo.y > ALTURA:
                inimigos.remove(inimigo)
            # Colisão com nave
            if inimigo.colliderect(pygame.Rect(nave_x, nave_y, 60, 60)):
                som_explosao.play()
                fim_de_jogo()
                return

        # Colisão tiro/inimigo
        for tiro in tiros[:]:
            for inimigo in inimigos[:]:
                if tiro.colliderect(inimigo):
                    tiros.remove(tiro)
                    inimigos.remove(inimigo)
                    som_explosao.play()
                    pontos += 1
                    break

        # Desenho
        tela.fill(PRETO)
        tela.blit(nave_img, (nave_x, nave_y))
        for tiro in tiros:
            pygame.draw.rect(tela, BRANCO, tiro)
        for inimigo in inimigos:
            tela.blit(inimigo_img, (inimigo.x, inimigo.y))

        texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(texto_pontos, (10, 10))

        pygame.display.flip()
        clock.tick(60)


def fim_de_jogo():
    global pontos
    while True:
        tela.fill(PRETO)
        desenhar_texto("GAME OVER", VERMELHO, 80, -50)
        desenhar_texto(f"Pontuação: {pontos}", BRANCO, 50, 40)
        desenhar_texto("Pressione R para Reiniciar ou ESC para Sair", BRANCO, 35, 120)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    jogo()
                    return
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def menu_inicial():
    while True:
        tela.fill(PRETO)
        desenhar_texto("SPACE SHOOTER", BRANCO, 80, -50)
        desenhar_texto("Pressione ENTER para começar", BRANCO, 40, 40)
        desenhar_texto("Pressione ESC para sair", BRANCO, 35, 100)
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
