import pygame


class Blueprint:
    """Шаблон постройки: строитель идёт его строить."""

    def __init__(self, kind, x, y, cost):
        self.kind = kind
        self.x = x
        self.y = y
        self.cost = cost
        self.alive = True
        self.progress = 0.0
        self.builder = None

    def get_rect(self):
        size = 50
        return pygame.Rect(self.x - size // 2,
                           self.y - size // 2, size, size)

    def handle_click(self, world, mx, my, button):
        return False

    def update(self, dt, world):
        pass

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (100, 200, 255), r, 2)
        if self.progress > 0:
            pygame.draw.rect(screen, (100, 200, 255),
                             (r.x, r.bottom - 4,
                              int(r.width * self.progress), 4))