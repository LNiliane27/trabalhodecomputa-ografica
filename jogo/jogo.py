import pygame
import random
import sys
from random import randint


pygame.init() 
pygame.mixer.init()

LARGURA = 500
ALTURA = 700
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Racer TopDown")

clock = pygame.time.Clock()
FPS = 60


LIMITE_ESQUERDO = 90
LIMITE_DIREITO = 410


fundo = pygame.image.load("img/fundo.png").convert()
fundo = pygame.transform.scale(fundo, (LARGURA, ALTURA))

PLAYER_W, PLAYER_H = 180, 160
ENEMY_W, ENEMY_H = 160, 140

carro_img = pygame.image.load("img/carro.png").convert_alpha()
carro_img = pygame.transform.scale(carro_img, (PLAYER_W, PLAYER_H))

carro_inimigo_img = pygame.image.load("img/obstaculo.png").convert_alpha()
carro_inimigo_img = pygame.transform.scale(carro_inimigo_img, (ENEMY_W, ENEMY_H))


try:
   
    pygame.mixer.music.load("sons/musica_fundo.mp3") 
   
    pygame.mixer.music.play(-1) 
    pygame.mixer.music.set_volume(0.5) 
except pygame.error as e:
    print(f"Erro ao carregar a música de fundo: {e}")
    


carro = pygame.Rect(LARGURA//2 - PLAYER_W//2, ALTURA - PLAYER_H - 20, PLAYER_W, PLAYER_H)
velocidade = 6

inimigos = []


velocidade_inimigo = 5.0  
velocidade_fundo = 5.0    
proximo_aumento_velocidade = 15 

spawn_evento = pygame.USEREVENT + 1
pygame.time.set_timer(spawn_evento, 900)

pontos = 0
fonte = pygame.font.SysFont("arial", 30)

scroll_y = 0
game_over = False


parede_esquerda = pygame.Rect(0, 0, LIMITE_ESQUERDO, ALTURA)
parede_direita = pygame.Rect(LIMITE_DIREITO, 0, LARGURA - LIMITE_DIREITO, ALTURA)


def criar_inimigo():
    x = random.randint(LIMITE_ESQUERDO, LIMITE_DIREITO - ENEMY_W)
    inimigos.append(pygame.Rect(x, -ENEMY_H - 10, ENEMY_W, ENEMY_H))



def hitbox_carro(rect):
    
    return rect.inflate(-130, -130)

def hitbox_inimigo(rect):
    
    return rect.inflate(-130, -130)



while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            # Para a música ao sair
            pygame.mixer.music.stop() 
            pygame.quit()
            sys.exit()
        if not game_over and evento.type == spawn_evento:
            criar_inimigo()

    teclas = pygame.key.get_pressed()

    if not game_over:

        
        if teclas[pygame.K_LEFT]:
            carro.x -= velocidade
            if carro.x < LIMITE_ESQUERDO:
                carro.x = LIMITE_ESQUERDO

        if teclas[pygame.K_RIGHT]:
            carro.x += velocidade
            if carro.x + carro.width > LIMITE_DIREITO:
                carro.x = LIMITE_DIREITO - carro.width

       
        for inimigo in inimigos[:]:
            inimigo.y += velocidade_inimigo

            if inimigo.y > ALTURA:
                inimigos.remove(inimigo)
                pontos += 1
                
                
                if pontos >= proximo_aumento_velocidade:
                    velocidade_inimigo += 0.5
                    velocidade_fundo += 0.5
                    proximo_aumento_velocidade += 15

            else:
                
                if hitbox_inimigo(inimigo).colliderect(hitbox_carro(carro)):
                    game_over = True

        
        scroll_y += velocidade_fundo 
        if scroll_y >= ALTURA:
            scroll_y = 0

    else:
        if teclas[pygame.K_r]:
            
            carro.x = LARGURA//2 - PLAYER_W//2
            inimigos.clear()
            pontos = 0
            game_over = False
            
           
            velocidade_inimigo = 5.0
            velocidade_fundo = 5.0
            proximo_aumento_velocidade = 15

   
    if not game_over:
        TELA.blit(fundo, (0, scroll_y - ALTURA))
        TELA.blit(fundo, (0, scroll_y))

        TELA.blit(carro_img, carro)

        for inimigo in inimigos:
            TELA.blit(carro_inimigo_img, inimigo)

        texto = fonte.render(f"Pontos: {pontos}", True, (255, 255, 255))
        TELA.blit(texto, (10, 10))

    else:
       
        TELA.fill((0, 0, 0))
        txt1 = fonte.render("GAME OVER", True, (255, 0, 0))
        txt2 = fonte.render(f"Pontos: {pontos}", True, (255, 255, 255))
        txt3 = fonte.render("Pressione R para reiniciar", True, (200, 200, 200))
        TELA.blit(txt1, (LARGURA//2 - txt1.get_width()//2, ALTURA//2 - 60))
        TELA.blit(txt2, (LARGURA//2 - txt2.get_width()//2, ALTURA//2 - 10))
        TELA.blit(txt3, (LARGURA//2 - txt3.get_width()//2, ALTURA//2 + 40))

    pygame.display.flip()
    clock.tick(FPS)