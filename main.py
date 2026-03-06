#imports
import pygame
import sys
#Init
pygame.init()

#logic
Run = True

#screen
Screen_width = 800
Screen_height = 600
Screen = pygame.display.set_mode((Screen_width, Screen_height))
Clock = pygame.time.Clock()
frames = 60

#fizyka
gravity = 0
player_movement = 0





#Classes
class Character(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image_og = pygame.image.load('Assets/Graphics/character_yellow_idle.png').convert_alpha()
        self.image = pygame.transform.rotozoom(self.image_og, 0, 0.5)
        self.rect = self.image.get_rect()
        #self.character_hitbox = pygame.Rect(50, 300, 128, 128)
        self.rect.bottom = y
        self.rect.x = x

class Floor(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('Assets/Graphics/terrain_grass_horizontal_middle.png')
        self.rect = self.image.get_rect()
        self.tile_height = self.image.get_height()
        self.tile_width = self.image.get_width()
        self.rect.y = Screen_height - self.tile_height
        

#objects
#sprites container
all_sprites = pygame.sprite.Group()

#objects
floor = Floor()
player = Character(50, floor.rect.top)

all_sprites.add(floor)
all_sprites.add(player)

#Functions
#renderowanie na ekranie
def render():
     #wypełnianie ekranu
    Screen.fill("white")
    #renderowanie postaci
    all_sprites.draw(Screen)
    #Screen.blit(player.image, player.rect)
   
    #renderowanie podłogi
    # for i in range (13):
    #     Screen.blit(floor.image, (i*floor.tile_width, floor.position))
    
    #odświeżanie okna
    pygame.display.flip()



#zdarzenia
def events():
    global Run
    global gravity
    global player_movement
    global player_hitbox
    for event in pygame.event.get():
        #zamknięcie gry
        if event.type == pygame.QUIT:
            Run = False
       #poruszanie postacią
        # if event.type == pygame.KEYDOWN:
        #     gravity = 0.25
        #     player_movement = -8
        #     player_movement =+ gravity
        #     player_hitbox.centery += player_movement
    pass



#main loop
while Run:
    
    #zdarzenia
    events()
   
    #renderowanie postaci na ekranie
    render()
    #ograniczanie fps
    Clock.tick(frames)

"""
TO DO:
rednerowanie tła z kilku różnych kafelków
Dodać grawitację do postaci
Dodać poruszanie się i skakanie
Dodać przeszkody
Dodać tło
"""