import pygame


pygame.init()

screen = pygame.display.set_mode((500,500))
pygame.display.set_caption("Flappy Bird")

score = 0

def change_bg():
    bgimg = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/bground.jpg')
    bg = pygame.transform.scale(bgimg, (500,500))
    screen.blit(bg, (0,0))

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('/Users/adhi/Desktop/Game Dev 2/Lesson11/flappybird.png')
        self.image = pygame.transform.scale(self.image, (60,50))
        self.rect = self.image.get_rect()



    
flappybird = Bird()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()


    change_bg()

    pygame.display.update()


    




