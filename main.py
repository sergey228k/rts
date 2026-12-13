import sys
import pygame
from settings import SCREEN_SIZE, TILE_SIZE
from core.camera import Camera
from core.world import World


def main():
    pygame.init()
    screen = SCREEN_SIZE
    clock = pygame.time.Clock()
    pygame.display.set_caption("RTS Demo")
    font = pygame.font.SysFont("arial", 20)

    camera = Camera()
    world = World()

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if world.placing:
                        world.placing = None
                    else:
                        running = False
                else:
                    world.handle_key(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx_screen, my_screen = event.pos
                mx, my = camera.screen_to_world(mx_screen, my_screen)
                world.handle_click(mx, my, event.button)

        keys = pygame.key.get_pressed()
        camera.update(dt, keys)
        world.update(dt)

        screen.fill((20, 20, 25))
        camera.draw_grid(screen, TILE_SIZE, step=4)
        world.draw(screen, camera)

        if world.placing == "barracks":
            mx_screen, my_screen = pygame.mouse.get_pos()
            pygame.draw.rect(screen, (100, 200, 255),
                             (mx_screen - 30, my_screen - 30, 60, 60), 2)

        screen.blit(font.render(f"Iron: {world.iron_count}", True, (200, 220, 255)), (10, 10))
        screen.blit(font.render(f"Wave: {world.wave_mgr.wave}  (next in {max(0, world.wave_mgr.timer):.1f}s)",
                                True, (255, 180, 180)), (10, 34))
        screen.blit(font.render("WASD — камера  |  ЛКМ — выделить строителя  |  ПКМ — приказ",
                                True, (180, 180, 180)), (10, 58))
        screen.blit(font.render("ПКМ по железу — добыча  |  B — построить казарму (30)  |  ЛКМ по казарме — стрелок (20)",
                                True, (150, 150, 150)), (10, 82))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()