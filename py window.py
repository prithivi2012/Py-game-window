import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("My first game")
x=50
y=50
running = True
while RuntimeWarning:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((255,255,255))
    pygame.draw.circle(screen,(0,0,255), (x,y), 30)

    pygame.display.update()
pygame.quit()


