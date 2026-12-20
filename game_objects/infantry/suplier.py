import pygame


class Supplier:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 16
        self.hp = 60
        self.max_hp = 60
        self.alive = True
        self.speed = 110
        self.armor = 0
        self.pierce = 0
        self.selected = False
        self.carry = 0
        self.carry_max = 20
        self.target_box = None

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
        self.target_box = None

    def order_gather(self, iron):
        pass

    def handle_click(self, world, mx, my, button):
        if button == 1:
            if self.get_rect().collidepoint(mx, my):
                self.selected = True
                return True
            return False
        return False

    def update(self, dt, world):
        if self.target_box is None or not self.target_box.alive:
            self.target_box = None
            for b in world.ammo_boxes:
                if b.alive and b.ammo < b.max_ammo:
                    self.target_box = b
                    break
        if self.target_box is None:
            return

        box = self.target_box
        dx = box.x - self.x
        dy = box.y - self.y
        dist = (dx * dx + dy * dy) ** 0.5
        if dist > 30:
            self.x += dx / dist * self.speed * dt
            self.y += dy / dist * self.speed * dt
        else:
            if world.supplies.storage > 0 and self.carry < self.carry_max:
                take = min(5, world.supplies.storage, self.carry_max - self.carry)
                world.supplies.take_from_storage(take)
                self.carry += take
            elif self.carry > 0:
                place = min(self.carry, box.max_ammo - box.ammo)
                box.ammo += place
                self.carry -= place

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (200, 160, 80), r)
        pygame.draw.rect(screen, (100, 80, 40), r, 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)