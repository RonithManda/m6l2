import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("Adding Sprite")
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    pygame.draw.rect(screen,"blue",pygame.Rect(100,100,100,100))
    pygame.display.flip()