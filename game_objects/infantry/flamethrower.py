import pygame


class Flamethrower:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 22
        self.hp = 600
        self.max_hp = 600
        self.alive = True
        self.speed = 70
        self.attack_range = 160
        self.cd = 0
        self.attack_cooldown = 1.5
        self.target = None
        self.selected = False
        self.armor = 4
        self.pierce = 4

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

    def update(self, dt, bugs, bullets, world=None):
        if self.cd > 0:
            self.cd -= dt
        if self.target is not None:
            tx, ty = self.target
            dx, dy = tx - self.x, ty - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 4:
                self.target = None
            else:
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt

        if self.cd <= 0:
            if world is not None and not world.supplies.can_shoot(self):
                return
            hit = False
            for b in bugs:
                if not b.alive:
                    continue
                d = ((self.x - b.x) ** 2 + (self.y - b.y) ** 2) ** 0.5
                if d <= self.attack_range:
                    dmg = 30
                    if world is not None:
                        dmg *= world.dmg_bonus
                    b.take_damage(dmg)
                    hit = True
            if hit:
                if world is not None:
                    world.supplies.consume(self)
                self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (180, 60, 20), r)
        pygame.draw.rect(screen, (90, 30, 10), r, 3)
        pygame.draw.circle(screen, (255, 200, 60),
                           (r.centerx, r.centery), 5)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 6, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 6, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)