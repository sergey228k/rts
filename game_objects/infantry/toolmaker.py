import pygame


class Toolmaker:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 16
        self.hp = 70
        self.max_hp = 70
        self.alive = True
        self.speed = 90
        self.armor = 0
        self.pierce = 0
        self.selected = False
        self.target = None
        self.workshop = None
        self.work_cd = 0
        self.work_time = 1.5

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
        if self.workshop is None or not self.workshop.alive:
            self.workshop = None
            best = 1e9
            for w in world.workshops:
                if not w.alive or w.order <= 0:
                    continue
                d = ((self.x - w.x) ** 2 + (self.y - w.y) ** 2) ** 0.5
                if d < best:
                    best = d
                    self.workshop = w

        if self.workshop is not None:
            w = self.workshop
            dx = w.x - self.x
            dy = w.y - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist > 30:
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt
            else:
                if self.work_cd > 0:
                    self.work_cd -= dt
                else:
                    self.work_cd = self.work_time
                    if w.order > 0:
                        w.order -= 1
                        w.ammo_stored += 1
                        if w.ammo_stored >= 10:
                            world.supplies.add_to_storage(w.ammo_stored)
                            w.ammo_stored = 0
            return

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
        pygame.draw.rect(screen, (140, 140, 200), r)
        pygame.draw.rect(screen, (70, 70, 100), r, 2)
        pygame.draw.line(screen, (200, 180, 60),
                         (r.centerx - 4, r.centery),
                         (r.centerx + 4, r.centery), 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)