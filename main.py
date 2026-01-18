import pygame
from my_class import *

pygame.init()

FPS = 60

WIDTH, HEIGHT = 500, 500

BLOCK_SIZE = 50
lvl_map = ["1111111111",
         "1111010010",
         "1010011001"]
blocks = []
x, y = 0, 0
for line in lvl_map:
    for num in line:
        if num == "1":
            blocks.append(Sprite(x, y, w=BLOCK_SIZE, h=BLOCK_SIZE,img=None, col=(255,255,255)))
window = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

#player = Builder(x=100, y=100, w=64, h=64, img="assets/player/player.png")
player = Sprite(x=0, y=400, w=100, h=0, color=(100, 0, 255))
ball = Circle(x=0, y=200, r=5, speedx=10, speedy=10)
btn = Button(text="Lol")

bg = "yellow"


game = True
while game: 
    # обробка подій (закриття вікна)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
    window.fill(bg)

    ball.move(window)
    ball.draw(window)
    # оновлення логіки гри
    # 
    #
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player.rect.x -= 10
    if keys[pygame.K_d]:
        player.rect.x += 10
#    if keys[pygame.K_w]:
#        player.rect.y -= 10
#    if keys[pygame.K_s]:
#        player.rect.y += 10

    for b in blocks:
        b.draw(window)
        if ball.rect.colliderect(b.rect):
            ball.dx *= -1
        if ball.rect.colliderect(player.rect):
            ball.dy *= -1

    # відмалювання сцени
    # 
    # 
    player.draw(window)
    btn.draw(window, True)
    # оновлення екрану
    # 
    # 
    clock.tick(FPS)
    pygame.display.flip()
# коректне завершення pygame
# pygame.quit()
