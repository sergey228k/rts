import pygame
from settings import MWidth, MHeight, SCREEN_SIZE


class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = 500

    def move(self, dx, dy):
        sw, sh = SCREEN_SIZE.get_size()
        self.x = max(0, min(self.x + dx, MWidth - sw))
        self.y = max(0, min(self.y + dy, MHeight - sh))

    def update(self, dt, keys):
        """Обновляет позицию по нажатым клавишам WASD/стрелки."""
        step = self.speed * dt
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.move(-step, 0)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.move(step, 0)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(0, -step)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(0, step)

    def apply(self, rect):
        """Переводит pygame.Rect из мира в экран."""
        return pygame.Rect(rect.x - self.x, rect.y - self.y,
                           rect.width, rect.height)

    def world_to_screen(self, x, y):
        return x - self.x, y - self.y

    def screen_to_world(self, x, y):
        return x + self.x, y + self.y

    def draw_grid(self, screen, tile_size, step=4):
        sw, sh = screen.get_size()
        step_px = tile_size * step
        start_x = -(self.x % step_px)
        start_y = -(self.y % step_px)
        color = (45, 45, 60)
        for gx in range(int(start_x), sw, step_px):
            pygame.draw.line(screen, color, (gx, 0), (gx, sh))
        for gy in range(int(start_y), sh, step_px):
            pygame.draw.line(screen, color, (0, gy), (sw, gy))