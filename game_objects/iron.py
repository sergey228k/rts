import pygame
import random
from settings import MWidth, MHeight


class Iron:
    def __init__(self, x=None, y=None):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 20
        self.amount = random.randint(20, 60)

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def handle_click(self, world, mx, my, button):
        return False

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (160, 160, 170), r)
        pygame.draw.rect(screen, (90, 90, 100), r, 2)
        if self.amount <= 0:
            # пустое железо — серое затемнение
            overlay = pygame.Surface((r.width, r.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 120))
            screen.blit(overlay, (r.x, r.y))


def spawn_random_iron(count=100):
    return [Iron() for _ in range(count)]