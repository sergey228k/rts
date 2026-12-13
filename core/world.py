import pygame
from game_objects.iron import spawn_random_iron
from game_objects.infantry.riffleman import Rifleman
from game_objects.infantry.builder import Builder
from game_objects.buildings.barracks import Barracks
from core.wave_manager import WaveManager


class World:
    def __init__(self):
        self.iron_count = 50
        self.irons = spawn_random_iron(40)
        self.bugs = []
        self.riflemen = []
        self.builders = [Builder(300, 400), Builder(340, 400)]
        self.barracks = [Barracks(500, 400)]
        self.bullets = []
        self.wave_mgr = WaveManager()
        self.placing = None       # None | 'barracks'
        self.build_cost = 30

    def spawn_rifleman(self, x, y):
        self.riflemen.append(Rifleman(x, y))

    def spawn_barracks(self, x, y):
        self.barracks.append(Barracks(x, y))

    def iron_at(self, mx, my, radius=18):
        for iron in self.irons:
            d = ((iron.x - mx) ** 2 + (iron.y - my) ** 2) ** 0.5
            if d <= radius and iron.amount > 0:
                return iron
        return None

    def handle_click(self, mx, my, button):

        if self.placing == "barracks":
            if button == 1:
                if self.iron_count >= self.build_cost:
                    self.iron_count -= self.build_cost
                    self.spawn_barracks(mx, my)
                    self.placing = None
            elif button == 3:
                self.placing = None
            return

        for b in self.barracks:
            if b.handle_click(self, mx, my, button):
                return

        if button == 1:

            for b in self.builders:
                b.selected = False
            for b in self.builders:
                if b.handle_click(self, mx, my, button):
                    return
        elif button == 3:

            for b in self.builders:
                if b.selected:
                    b.handle_click(self, mx, my, button)

    def handle_key(self, key):
        if key == pygame.K_b:
            if self.iron_count >= self.build_cost:
                self.placing = "barracks"

    def update(self, dt):
        self.wave_mgr.update(dt, self.bugs)

        for b in self.builders:
            b.update(dt, self)
        for rm in self.riflemen:
            rm.update(dt, self.bugs, self.bullets)
        for bar in self.barracks:
            bar.update(dt, self)

        targets = self.builders + self.riflemen + self.barracks
        for bug in self.bugs:
            bug.update(dt, targets)

        for p in self.bullets:
            p.life -= dt
            if p.target is None or not p.target.alive:
                p.alive = False
                continue
            dx = p.target.x - p.x
            dy = p.target.y - p.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 8:
                p.target.take_damage(p.damage)
                p.alive = False
                continue
            p.x += dx / dist * p.speed * dt
            p.y += dy / dist * p.speed * dt
            if p.life <= 0:
                p.alive = False

        self.bugs = [b for b in self.bugs if b.alive]
        self.builders = [b for b in self.builders if b.alive]
        self.riflemen = [r for r in self.riflemen if r.alive]
        self.barracks = [b for b in self.barracks if b.alive]
        self.bullets = [p for p in self.bullets if p.alive]

    def draw(self, screen, camera):
        for iron in self.irons:
            iron.draw(screen, camera)
        for bar in self.barracks:
            bar.draw(screen, camera)
        for b in self.builders:
            b.draw(screen, camera)
        for rm in self.riflemen:
            rm.draw(screen, camera)
        for bug in self.bugs:
            bug.draw(screen, camera)
        for p in self.bullets:
            sx, sy = camera.world_to_screen(p.x, p.y)
            pygame.draw.circle(screen, (255, 240, 100), (int(sx), int(sy)), 3)