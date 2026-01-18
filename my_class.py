import pygame
from random import randint

pygame.init()

class Text:
    def __init__(self, x, y, size, col):
        self.x = x
        self.y = y
        self.size = size
        self.col = col
        self.font = pygame.font.Font(None, size)

    def text(self, txt, col=(255, 255, 255)):
        self.txt = self.font.render(txt, True, col)
        
    def draw(self, screen):
        screen.blit(self.txt, (self.x, self.y))

class Button():
    def __init__(self, x=0, y=0, w=40, h=10, text_color=(255,255,255), text_size=16, img=None, text=None, text_state=False, img_state=False):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text_obj = Text(w*h + x, w*h + y, text_size, text_color)
        if text != None:
            self.text = text
        self.text_color = text_color
        self.text_state = text_state
        self.rect = pygame.Rect(x, y, w, h)
        if img != None:
            self.img = pygame.image.load(img)
        self.img_state = img_state

    def draw(self, window, text_state=False, img_state=False):
        x, y = self.rect.x, self.rect.y
        if img_state == True:
            window.blit(self.img, (x, y))
        if text_state == True:
            self.text_obj.text(self.text, True, self.text_color)
    

class Object:
    def __init__(self, x, y, w, h, img):
        self.x = x 
        self.y = y
        self.w = w
        self.h = h
        self.rect = pygame.Rect(x, y, w, h)
        self.img = pygame.image.load(img) 
   
    def draw(self, window):
        x, y = self.rect.x, self.rect.y
        window.blit(self.img, (x, y))


class Sprite:
    def __init__(self, x, y, w, h, img, col=(255,255,255)):
        self.rect = pygame.Rect(x, y, w, h)
        if self.img:
            self.img = pygame.image.load(img)
        self.col = col

    def draw(self,window):
        if self.img:
            window.blit(self.img, self.rect)
        else: pass

class Builder(Sprite):
   def __init__(self, x, y, w, h, img):
       super().__init__(x, y, w, h, img)

   def build(object, clickx, clicky): 
       build_state = 1
       build_object = object
       posx, posy = clickx, clicky

class Circle:
    def __init__(self, x=50, y=50, r=30, w=10, h=10, col=(255, 255, 255), speedx=0, speedy=0):
        self.r = r
        self.rect = pygame.Rect(x, y, r * 2, r * 2,)
        self.w = w
        self.h = h
        self.col = col
        self.speedx = speedx
        self.speedy = speedy
        self.dx, self.dy = 1, -1

    def draw(self, window):
        pygame.draw.circle(window, self.col, self.rect.center, self.r)
    
    # Изменяет местоположения круга случайно
    def move(self, window):
        self.rect.x += self.speed * self.dx
        self.rect.y += self.speed * self.dx
        if self.rect.x <= 0 or self.rect.right >= window.get_width():
            self.dx *= -1
            self.speed = randint(1, 8)
        if self.rect.y <= 0:
            self.dy *= -1
            self.speed = randint(1, 8)