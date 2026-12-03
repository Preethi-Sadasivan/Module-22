import pygame

pygame.init()

BLUE = pygame.Color('blue')
RED = pygame.Color('red')

GREEN = pygame.Color('green')


screen_width, screen_height  = 500 , 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Add sprite')
screen.fill((BLUE))

class sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()

        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        self.rect = self.image.get_rect()

        self.velocity = [([1]),([1])]
    
    def move(self):
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT]: x -= 3
        if pressed[pygame.K_RIGHT]: x += 3
        if pressed[pygame.K_UP]: y -= 3
        if pressed[pygame.K_DOWN]: y += 3

all_sprite_list = pygame.sprite.Group()
sp1 = sprite(GREEN, 20, 20)
all_sprite_list.add(sp1)

x,y = 30, 30
sprite_width, sprite_height = 20, 20


done = False
clock = pygame.time.Clock()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
            
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_LEFT]: x -= 3
    if pressed[pygame.K_RIGHT]: x += 3
    if pressed[pygame.K_UP]: y -= 3
    if pressed[pygame.K_DOWN]: y += 3
    

    x = min(max(0, x), screen_width - sprite_width)
    y = min(max(0, y), screen_height - sprite_height)        
    screen.fill((BLUE))
    pygame.draw.rect(screen, (RED), pygame.Rect(x, y, sprite_width, sprite_height))
    

    pygame.display.flip()
    clock.tick(60)
pygame.quit()