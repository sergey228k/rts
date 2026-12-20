import sys
import random
import pygame
from settings import SCREEN_SIZE, TILE_SIZE
from core.camera import Camera
from core.world import World
from core.ui import UI
from core.effects import EffectManager
from core.difficulty import Difficulty
from core.minimap import Minimap
from core.save_manager import save_world, load_world
from core.selection import Selection
from core.achievements import AchievementManager
from core.settings_menu import SettingsMenu
from game_objects.obstackles.rock import Rock


def make_world(screen, difficulty, effects):
    w = World(screen.get_size(), difficulty, effects)
    for _ in range(25):
        x = random.randint(200, 9000)
        y = random.randint(200, 4500)
        w.rocks.append(Rock(x, y))
    return w


def choose_difficulty(screen, font_big):
    options = [("easy", "Легко"), ("normal", "Нормально"),
               ("hard", "Сложно"), ("nightmare", "Кошмар")]
    while True:
        screen.fill((20, 20, 25))
        title = font_big.render("Выберите сложность", True, (230, 230, 230))
        screen.blit(title, (screen.get_width() // 2 - title.get_width() // 2, 120))
        rects = []
        for i, (lid, label) in enumerate(options):
            r = pygame.Rect(screen.get_width() // 2 - 120, 200 + i * 70, 240, 50)
            pygame.draw.rect(screen, (40, 50, 70), r)
            pygame.draw.rect(screen, (120, 120, 180), r, 2)
            t = font_big.render(label, True, (230, 230, 230))
            screen.blit(t, (r.centerx - t.get_width() // 2,
                            r.centery - t.get_height() // 2))
            rects.append((r, lid))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for r, lid in rects:
                    if r.collidepoint(event.pos):
                        return Difficulty(lid)


def main():
    pygame.init()
    screen = SCREEN_SIZE
    clock = pygame.time.Clock()
    pygame.display.set_caption("RTS Demo")
    font_big = pygame.font.SysFont("arial", 26)

    difficulty = choose_difficulty(screen, font_big)
    effects = EffectManager()
    camera = Camera()
    world = make_world(screen, difficulty, effects)
    ui = UI(screen.get_size())
    minimap = Minimap(screen.get_size())
    selection = Selection()
    achievements = AchievementManager()
    settings_menu = SettingsMenu(screen.get_size())
    in_settings = False

    paused = False
    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if in_settings:
                    if event.key == pygame.K_ESCAPE:
                        in_settings = False
                        settings_menu.apply(camera)
                    else:
                        settings_menu.handle_key(event.key)
                    continue

                if event.key == pygame.K_ESCAPE:
                    if world.placing:
                        world.placing = None
                    else:
                        running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_F5:
                    save_world(world)
                elif event.key == pygame.K_F9:
                    load_world(world)
                elif event.key == pygame.K_F1:
                    effects = EffectManager()
                    world = make_world(screen, difficulty, effects)
                elif event.key == pygame.K_F2:
                    in_settings = True
                elif event.key == pygame.K_r and not world.hq.alive:
                    effects = EffectManager()
                    world = make_world(screen, difficulty, effects)

            elif event.type == pygame.MOUSEBUTTONDOWN and not paused:
                if in_settings:
                    continue
                mx_screen, my_screen = event.pos
                if ui.handle_click(mx_screen, my_screen, world, minimap, camera):
                    continue
                mx_world, my_world = camera.screen_to_world(mx_screen, my_screen)
                if event.button == 1:
                    selection.begin(mx_screen, my_screen)
                elif event.button == 3:
                    world.handle_click(mx_world, my_world, 3)

            elif event.type == pygame.MOUSEBUTTONUP and not paused:
                if event.button == 1 and selection.active:
                    mx_screen, my_screen = event.pos
                    selection.update(mx_screen, my_screen)
                    sx1, sy1 = selection.start
                    sx2, sy2 = selection.end
                    w1x, w1y = camera.screen_to_world(sx1, sy1)
                    w2x, w2y = camera.screen_to_world(sx2, sy2)
                    selection.start = (w1x, w1y)
                    selection.end = (w2x, w2y)
                    world.clear_selection()
                    selection.finish(world)
                    if abs(sx2 - sx1) < 6 and abs(sy2 - sy1) < 6:
                        mx_world, my_world = camera.screen_to_world(sx1, sy1)
                        world.handle_click(mx_world, my_world, 1)

            elif event.type == pygame.MOUSEMOTION:
                if selection.active:
                    selection.update(*event.pos)

        keys = pygame.key.get_pressed()
        if not in_settings:
            camera.update(dt, keys)
        if not paused and not in_settings and world.hq.alive:
            world.update(dt)
            effects.update(dt)
            achievements.update(world, dt)

        # --- отрисовка ---
        screen.fill((20, 20, 25))
        if not in_settings:
            if settings_menu.show_grid:
                camera.draw_grid(screen, TILE_SIZE, step=4)
            if world.placing:
                camera.draw_build_grid(screen, cell=50)
            world.draw(screen, camera)
            effects.draw(screen, camera)

            if world.placing:
                mx_screen, my_screen = pygame.mouse.get_pos()
                mx_world, my_world = camera.screen_to_world(mx_screen, my_screen)
                gx, gy = world.snap_to_grid(mx_world, my_world)
                sx, sy = camera.world_to_screen(gx, gy)
                size = 30
                if world.placing == "barracks":
                    size = 60
                elif world.placing == "wall":
                    size = 40
                elif world.placing == "warehouse":
                    size = 50
                elif world.placing == "house":
                    size = 44
                elif world.placing == "tower":
                    size = 36
                elif world.placing == "workshop":
                    size = 50
                elif world.placing == "hangar":
                    size = 80
                elif world.placing == "ammo_box":
                    size = 30
                pygame.draw.rect(screen, (100, 200, 255),
                                 (sx - size // 2, sy - size // 2, size, size), 2)
                pygame.draw.rect(screen, (80, 160, 200),
                                 (sx - 25, sy - 25, 50, 50), 1)

            ui.draw(screen, world, camera, minimap)
            achievements.draw(screen)
            selection.draw(screen, camera)

            if paused:
                overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 120))
                screen.blit(overlay, (0, 0))
                t = font_big.render("ПАУЗА (Space)", True, (230, 230, 230))
                screen.blit(t, (screen.get_width() // 2 - t.get_width() // 2,
                                screen.get_height() // 2))

            if not world.hq.alive:
                overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 180))
                screen.blit(overlay, (0, 0))
                go = pygame.font.SysFont("arial", 48).render(
                    "GAME OVER — нажми R", True, (255, 80, 80))
                screen.blit(go, (screen.get_width() // 2 - go.get_width() // 2,
                                 screen.get_height() // 2))

        if in_settings:
            settings_menu.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()