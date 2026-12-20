import pygame


class Digger:
    """Копатель: добывает мешок (50 железа) и несёт на базу."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 14
        self.hp = 40
        self.max_hp = 40
        self.alive = True
        self.speed = 100
        self.target = None
        self.target_iron = None
        self.gather_cd = 0
        self.gather_time = 1.2         # медленнее в ~3 раза
        self.gather_amount = 5
        self.bag = 0                    # сколько в мешке
        self.bag_max = 50
        self.delivering = False
        self.selected = False
        self.armor = 0
        self.pierce = 0

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def order_move(self, x, y):
        self.target = (x, y)
        self.target_iron = None
        self.delivering = False

    def order_gather(self, iron):
        self.target_iron = iron
        self.target = (iron.x, iron.y)
        self.delivering = False

    def handle_click(self, world, mx, my, button):
        if button == 1:
            if self.get_rect().collidepoint(mx, my):
                self.selected = True
                return True
            return False
        if button == 3 and self.selected:
            iron = world.iron_at(mx, my)
            if iron:
                self.order_gather(iron)
            else:
                self.order_move(mx, my)
            return True
        return False

    def update(self, dt, world):
        # если мешок полон — идём на базу
        if self.bag >= self.bag_max:
            self.delivering = True
            self.target = (world.hq.x, world.hq.y)

        if self.target is None:
            return

        tx, ty = self.target
        dx, dy = tx - self.x, ty - self.y
        dist = (dx * dx + dy * dy) ** 0.5
        if dist > 4:
            self.x += dx / dist * self.speed * dt
            self.y += dy / dist * self.speed * dt
            return

        if self.delivering:
            world.iron_count += self.bag
            self.bag = 0
            self.delivering = False
            self.target = None
            return

        if self.target_iron is not None:
            self._gather(dt, world)

    def _gather(self, dt, world):
        iron = self.target_iron
        if iron is None or iron.amount <= 0:
            self.target = None
            self.target_iron = None
            return
        if self.gather_cd > 0:
            self.gather_cd -= dt
            return
        bonus = 1
        for w in world.warehouses:
            if w.alive and w.near(self.x, self.y):
                bonus = 2
                break
        taken = min(3 * bonus * world.gather_bonus, iron.amount)
        iron.amount -= taken
        world.iron_count += taken
        self.gather_cd = self.gather_time

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (200, 140, 60), r)
        pygame.draw.rect(screen, (100, 60, 20), r, 2)
        # мешок
        if self.bag > 0:
            ratio = self.bag / self.bag_max
            pygame.draw.rect(screen, (160, 160, 160),
                             (r.x, r.y - 10, r.width, 3))
            pygame.draw.rect(screen, (220, 220, 220),
                             (r.x, r.y - 10, int(r.width * ratio), 3))
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)