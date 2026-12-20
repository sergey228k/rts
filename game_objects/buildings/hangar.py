import pygame


class Hangar:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 80
        self.hp = 900
        self.max_hp = 900
        self.alive = True
        self.armor = 3
        self.menu_open = False
        self.produce_cd = 0
        self.produce_time = 8.0
        self.truck_cost = 100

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

    def order_truck(self, world):
        if self.produce_cd > 0:
            return False
        if world.iron_count < self.truck_cost:
            return False
        world.iron_count -= self.truck_cost
        self.produce_cd = self.produce_time
        return True

    def update(self, dt, world):
        if self.produce_cd > 0:
            self.produce_cd -= dt
            if self.produce_cd <= 0:
                from game_objects.vehicle.supply_truck import SupplyTruck
                world.trucks.append(SupplyTruck(self.x, self.y + 70))

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (100, 110, 130), r)
        pygame.draw.rect(screen, (50, 60, 70), r, 3)
        pygame.draw.rect(screen, (40, 50, 60),
                         (r.centerx - 20, r.bottom - 25, 40, 25), 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 8, r.width, 4))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 8, int(r.width * self.hp / self.max_hp), 4))