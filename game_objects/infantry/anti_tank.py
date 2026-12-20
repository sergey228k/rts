import pygame


class Medick:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 16
        self.hp = 80
        self.max_hp = 80
        self.alive = True
        self.speed = 110
        self.heal_range = 120
        self.heal_amount = 10
        self.heal_cd = 0
        self.heal_cooldown = 1.0
        self.armor = 0
        self.pierce = 0
        self.target = None
        self.selected = False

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

    def order_gather(self, iron):
        pass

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

    def update(self, dt, world):
        if self.heal_cd > 0:
            self.heal_cd -= dt
        if self.target is not None:
            tx, ty = self.target
            dx, dy = tx - self.x, ty - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 4:
                self.target = None
            else:
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt

        if self.heal_cd > 0:
            return
        allies = world.all_units()
        best = None
        best_missing = 0
        for a in allies:
            if not a.alive or a is self:
                continue
            if a.hp >= a.max_hp:
                continue
            d = ((self.x - a.x) ** 2 + (self.y - a.y) ** 2) ** 0.5
            if d <= self.heal_range:
                missing = a.max_hp - a.hp
                if missing > best_missing:
                    best_missing = missing
                    best = a
        if best is not None:
            best.hp = min(best.max_hp, best.hp + self.heal_amount)
            self.heal_cd = self.heal_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (240, 240, 240), r)
        pygame.draw.rect(screen, (150, 150, 150), r, 2)
        pygame.draw.line(screen, (220, 40, 40),
                         (r.centerx - 4, r.centery),
                         (r.centerx + 4, r.centery), 3)
        pygame.draw.line(screen, (220, 40, 40),
                         (r.centerx, r.centery - 4),
                         (r.centerx, r.centery + 4), 3)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)