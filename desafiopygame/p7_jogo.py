import pygame
import random
import os

pygame.init()
pygame.mixer.init()

ROXO  = (160, 32, 240)
ROSA  = (255, 105, 180)
LILAS = (200, 162, 200)
AZUL  = (0, 0, 255)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

LARGURA = 500
ALTURA = 400
janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogador vs Blocos")

som_colisao = None

if os.path.exists("colisao.wav"):
    som_colisao = pygame.mixer.Sound("colisao.wav")
else:
    print("⚠️ Arquivo 'colisao.wav' não encontrado (coloque-o na mesma pasta).")

if os.path.exists("fundo.mp3"):
    pygame.mixer.music.load("fundo.mp3")
    pygame.mixer.music.play(-1)  
else:
    print("⚠️ Arquivo 'fundo.mp3' não encontrado (música de fundo não será tocada).")

class Jogador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.surf = pygame.Surface((40, 40))
        self.surf.fill(BRANCO)
        self.rect = self.surf.get_rect(center=(LARGURA // 2, ALTURA - 50))
        self.vel = 6

    def update(self, teclas):
        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.vel
        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.vel
        if teclas[pygame.K_UP]:
            self.rect.y -= self.vel
        if teclas[pygame.K_DOWN]:
            self.rect.y += self.vel

        self.rect.x = max(0, min(LARGURA - self.rect.width, self.rect.x))
        self.rect.y = max(0, min(ALTURA - self.rect.height, self.rect.y))

class Bloco(pygame.sprite.Sprite):
    def __init__(self, cor):
        super().__init__()
        self.surf = pygame.Surface((30, 30))
        self.surf.fill(cor)
        self.cor = cor
        self.rect = self.surf.get_rect(
            center=(random.randint(20, LARGURA - 20), random.randint(-150, -40))
        )
        self.vel = random.randint(3, 6)

    def update(self):
        self.rect.y += self.vel
        if self.rect.top > ALTURA:
            self.rect.center = (random.randint(20, LARGURA - 20), random.randint(-150, -40))
            self.vel = random.randint(3, 6)

player = Jogador()
todos = pygame.sprite.Group()
blocos = pygame.sprite.Group()
todos.add(player)

cores_blocos = [ROXO, ROSA, LILAS, AZUL]
for i in range(8):
    cor = random.choice(cores_blocos)
    b = Bloco(cor)
    blocos.add(b)
    todos.add(b)

clock = pygame.time.Clock()
rodando = True
pontos = 0
fonte = pygame.font.Font(None, 36)

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()
    player.update(teclas)
    blocos.update()

    bloco_colidido = pygame.sprite.spritecollideany(player, blocos)
    if bloco_colidido:
        pontos += 1
        player.surf.fill(bloco_colidido.cor)
        if som_colisao:
            som_colisao.play()
        bloco_colidido.rect.center = (
            random.randint(20, LARGURA - 20),
            random.randint(-150, -40)
        )

    janela.fill(PRETO)

    for entidade in todos:
        janela.blit(entidade.surf, entidade.rect)

    texto = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    janela.blit(texto, (10, 10))

    pygame.display.flip()
    clock.tick(40)

pygame.quit()
