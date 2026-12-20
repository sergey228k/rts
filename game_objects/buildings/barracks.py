import pygame


class Barracks:
    MAX_QUEUE = 5

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 60
        self.hp = 800
        self.max_hp = 800
        self.alive = True
        self.menu_open = False
        self.recruits = [
            ("builder",  "Строитель", 20, 2.5),
            ("soldier",  "Солдат",    30, 3.0),
            ("digger",   "Копатель",  25, 2.5),
        ]
        self.queue = []
        self.armor = 3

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
        if button != 1:
            return False
        if self.get_rect().collidepoint(mx, my):
            self.menu_open = not self.menu_open
            return True
        return False

    def order_produce(self, world, rid, cost, t):
        if len(self.queue) >= self.MAX_QUEUE:
            return False
        if world.iron_count < cost:
            return False
        if not world.can_recruit():
            return False
        world.iron_count -= cost
        self.queue.append([rid, cost, t, t])
        return True

    def update(self, dt, world):
        if not self.queue:
            return
        self.queue[0][3] -= dt
        if self.queue[0][3] <= 0:
            rid = self.queue[0][0]
            world.spawn_from_barracks(rid, self.x, self.y + 50)
            self.queue.pop(0)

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
        if self.queue:
            ratio = 1 - self.queue[0][3] / self.queue[0][2]
            pygame.draw.rect(screen, (100, 200, 255),
                             (r.x, r.bottom + 4, int(r.width * ratio), 3))