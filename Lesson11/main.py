import pygame
import random

pygame.init()

width = 700
height = 700
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flappy Bird")

def change_bg(img):
    background = pygame.image.load(img)
    background_image = pygame.transform.scale(background, (width, height))
    screen.blit(background_image, (0, 0))

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.fly_img = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/flappybird.png')
        self.fall_img = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/flappybirdfall.png')
        self.fly_img = pygame.transform.scale(self.fly_img, (80, 60))
        self.fall_img = pygame.transform.scale(self.fall_img, (100, 80))
        self.image = self.fly_img
        self.rect = self.image.get_rect()
        self.rect.center = (250, 250)
        self.falling = False

    def move(self, keys):
        moving = False
        if keys[pygame.K_UP] and self.rect.y > 0:
            self.rect.y -= 5
            moving = True
        if keys[pygame.K_DOWN] and self.rect.y < 625:
            self.rect.y += 5
            moving = True
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= 5
            moving = True
        if keys[pygame.K_RIGHT] and self.rect.x < 625:
            self.rect.x += 5
            moving = True

        if moving == False:
            if self.rect.y < 625:
                self.rect.y += 3
            self.image = self.fall_img
        else:
            self.image = self.fly_img

class Pipes(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/pipe.png')
        self.image = pygame.transform.scale(self.image, (50, 100))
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

black = (0, 0, 0)
score = 0
clock = pygame.time.Clock()
myFont = pygame.font.SysFont("Times New Roman", 22)
text = myFont.render("Score = " + str(score), True, black)

playing = True
while playing:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False

    change_bg('/Users/adhi/Desktop/Game Dev 2/Lesson11/bground.jpg')
    keys = pygame.key.get_pressed()
    flappybird.move(keys)

    pipes_hit_list = pygame.sprite.spritecollide(flappybird, pipes_list, dokill=True)
    for pipe in pipes_hit_list:
        score += 1
        text = myFont.render("Score = " + str(score), True, black)

    screen.blit(text, (20, 20))
    allsprites.draw(screen)
    pygame.display.update()

pygame.quit()


