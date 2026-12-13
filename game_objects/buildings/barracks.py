import pygame


class Barracks:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 60
        self.hp = 800
        self.max_hp = 800
        self.alive = True
        self.produce_cd = 0
        self.produce_cost = 20
        self.produce_time = 3.0

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def handle_click(self, world, mx, my, button):
        """ЛКМ по казарме — заказ стрелка."""
        if button != 1:
            return False
        if self.get_rect().collidepoint(mx, my):
            self.order_produce(world)
            return True
        return False

    def order_produce(self, world):
        if self.produce_cd > 0:
            return False
        if world.iron_count < self.produce_cost:
            return False
        world.iron_count -= self.produce_cost
        self.produce_cd = self.produce_time
        return True

    def update(self, dt, world):
        if self.produce_cd > 0:
            self.produce_cd -= dt
            if self.produce_cd <= 0:
                world.spawn_rifleman(self.x, self.y + 50)

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (110, 80, 50), r)
        pygame.draw.rect(screen, (60, 40, 20), r, 3)
        pygame.draw.polygon(screen, (150, 60, 60), [
            (r.left, r.top), (r.right, r.top), (r.centerx, r.top - 18),
        ])
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 8, r.width, 4))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 8, int(r.width * self.hp / self.max_hp), 4))
        if self.produce_cd > 0:
            ratio = 1 - self.produce_cd / self.produce_time
            pygame.draw.rect(screen, (100, 200, 255),
                             (r.x, r.bottom + 4, int(r.width * ratio), 3))