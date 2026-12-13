import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    screen.fill((20, 20, 25))
    pygame.draw.rect(screen, (255, 0, 0), (100, 100, 200, 200))
    pygame.draw.circle(screen, (0, 255, 0), (400, 300), 80)
    pygame.draw.line(screen, (255, 255, 0), (0, 0), (800, 600), 3)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()