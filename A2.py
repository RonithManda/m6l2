import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("Moving Sprite")
colors={'red':pygame.Color('red'),
        'green':pygame.Color('green'),
        'blue':pygame.Color('blue')
}
current_color=colors['red']
x,y=100,100
clock=pygame.time.Clock()
done=False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True
    pressed=pygame.key.get_pressed()
    if pressed[pygame.K_LEFT]:x-=3
    if pressed[pygame.K_RIGHT]:x+=3
    if pressed[pygame.K_DOWN]:y+=3
    if pressed[pygame.K_UP]:y-=3

    screen.fill((0,0,0))
    pygame.draw.rect(screen,current_color,pygame.Rect(x,y,100,100))
    pygame.display.flip()
    clock.tick(90)
pygame.quit
