import pygame, sys
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("Dino in Space")
screen.fill("lightpink")
pygame.display.update()
class Dino(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image=pygame.image.load("dino.png")
        self.rect=self.image.get_rect()
        self.rect.center=[x,y]
    def update(self,key_pressed):
        if key_pressed[pygame.K_UP]:
            self.rect.move_ip(0,-5)
        if key_pressed[pygame.K_DOWN]:
            self.rect.move_ip(0,5)
        if key_pressed[pygame.K_LEFT]:
            self.rect.move_ip(-5,0)
        if key_pressed[pygame.K_RIGHT]:
            self.rect.move_ip(5,0)
dino1=Dino(300,300)
dino2=Dino(200,200)
dinogroup=pygame.sprite.Group()
dinogroup.add(dino1)
dinogroup.add(dino2)
while True:
    screen.fill("pink")
    dinogroup.draw(screen)
    key_pressed=pygame.key.get_pressed()
    dino1.update(key_pressed)
    dino2.update(key_pressed)
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            sys.exit()
