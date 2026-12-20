import pygame


class SupplyTruck:
    """Машина поставщика: хранит 1000 патронов, вмещает 8 солдат."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 50
        self.hp = 400
        self.max_hp = 400
        self.alive = True
        self.armor = 3
        self.speed = 120
        self.ammo = 1000
        self.max_ammo = 1000
        self.passengers = []
        self.max_passengers = 8
        self.selected = False
        self.target = None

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

    def handle_click(self, world, mx, my, button):
        if button == 1:
            if self.get_rect().collidepoint(mx, my):
                self.selected = True
                return True
            return False
        if button == 3 and self.selected:
            self.order_move(mx, my)
            return True
        return False

    def board_soldier(self, soldier):
        if len(self.passengers) >= self.max_passengers:
            return False
        if soldier not in self.passengers:
            self.passengers.append(soldier)
            soldier.alive = False
        return True

    def update(self, dt, world):
        if self.target is not None:
            tx, ty = self.target
            dx, dy = tx - self.x, ty - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 4:
                self.target = None
            else:
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (100, 120, 140), r)
        pygame.draw.rect(screen, (50, 60, 80), r, 3)
        pygame.draw.circle(screen, (30, 30, 30),
                           (r.x + 10, r.bottom), 6)
        pygame.draw.circle(screen, (30, 30, 30),
                           (r.right - 10, r.bottom), 6)
        if self.ammo > 0:
            ratio = min(1, self.ammo / self.max_ammo)
            pygame.draw.rect(screen, (200, 180, 60),
                             (r.x + 6, r.bottom - 10,
                              int((r.width - 12) * ratio), 3))
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 7, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 7, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)