#Write a Python program to add two sprites and create a custom event of changing the colour of the sprites.
import pygame
import random


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

class ColorChangingSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
   
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        
        self.rect = self.image.get_rect()
 
        self.rect.x = x
        self.rect.y = y
        self.original_color = color

    def change_color(self, new_color):
        self.image.fill(new_color)


pygame.init()


screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Custom Event Color Change")


all_sprites_list = pygame.sprite.Group()


sprite1 = ColorChangingSprite(RED, 50, 50, 100, 150)
all_sprites_list.add(sprite1)

sprite2 = ColorChangingSprite(BLUE, 50, 50, 400, 150)
all_sprites_list.add(sprite2)


CHANGE_COLOR_EVENT = pygame.USEREVENT + 1

pygame.time.set_timer(CHANGE_COLOR_EVENT, 1000)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR_EVENT:
            colors = [RED, GREEN, BLUE, (255, 255, 0), (0, 255, 255), (255, 0, 255)]
            new_color1 = random.choice(colors)
            new_color2 = random.choice(colors)
            sprite1.change_color(new_color1)
            sprite2.change_color(new_color2)
    screen.fill(WHITE)
    all_sprites_list.draw(screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
