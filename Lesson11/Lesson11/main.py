import pygame
import random

pygame.init()

width = 700
height = 700
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Flappy Bird")

score = 0
anim = ' '

def change_bg():
    bgimg = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/bground.jpg')
    bg = pygame.transform.scale(bgimg, (width, height))
    screen.blit(bg, (0,0))

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(anim)
        self.image = pygame.transform.scale(self.image, (100,80))
        self.rect = self.image.get_rect()
        self.rect.center = (250,250)

    def animation(self):
        if falling == True:
            anim = '/Users/adhi/Desktop/Game Dev 2/Lesson11/flappybirdfall.png'
        else:
            anim = '/Users/adhi/Desktop/Game Dev 2/Lesson11/flappybird.png'
        

class Pipes(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/pipe.png')
        self.image = pygame.transform.scale(self.image, (50,100))
        self.rect = self.image.get_rect()

pipes_list = pygame.sprite.Group()
allsprites = pygame.sprite.Group()

flappybird = Bird()
allsprites.add(flappybird)

for i in range(40):
    pipe = Pipes()
    pipe.rect.x = random.randrange(width)
    pipe.rect.y = random.randrange(height)
    pipes_list.add(pipe)
    allsprites.add(pipe)

falling = False

score = 0
myFont = pygame.font.SysFont('Times New Roman',22)
text = myFont.render("Score = " + str(0), True, (0,0,0))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
    change_bg()



    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        if flappybird.rect.y > 0:
            flappybird.rect.y -= 2
    if keys[pygame.K_DOWN]:
        if flappybird.rect.y < 675:
            flappybird.rect.y += 2
    if keys[pygame.K_LEFT]:
        if flappybird.rect.x > 0:
            flappybird.rect.x -= 2
    if keys[pygame.K_RIGHT]:
        if flappybird.rect.x < 675:
            flappybird.rect.x += 2
    if flappybird.rect.y < 675:
        flappybird.rect.y += 1
    
    if pygame.key.get_pressed == False:
        falling = True

    pipes_hit_list = pygame.sprite.spritecollide(flappybird, pipes_list, (0,0,0))

    for pipes in pipes_hit_list:
        score += 1
        text = myFont.render("Score = " + str(score), True, (0,0,0))
    screen.blit(text, (100,100))

    # change_bg()
    allsprites.draw(screen)

    pygame.display.update()





