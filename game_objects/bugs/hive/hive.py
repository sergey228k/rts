import pygame
import random
import math
from settings import MWidth, MHeight
from game_objects.hive.core import HiveCore
from game_objects.hive.sections import Section, SECTION_TYPES


class Hive:
    def __init__(self, x, y, is_swarm=False):
        self.x = x
        self.y = y
        self.is_swarm = is_swarm

        core_r = 35 if not is_swarm else 25
        core_hp = 1500 if not is_swarm else 700
        self.core = HiveCore(x, y, radius=core_r, hp=core_hp)

        self.hp = core_hp
        self.max_hp = core_hp
        self.alive = True
        self.core_radius = core_r

        self.armor = 2
        self.spawn_cd = 0
        self.spawn_interval = 4.0
        self.spawn_count = 1
        self.biomass = 50.0
        self.biomass_income = 0.5
        self.biomass_upkeep = 0.3
        self.grow_timer = 30.0
        self.grow_interval = 45.0
        self.sections = []
        self.bug_types = ["mini"]
        self.turret_cd = 0
        self.turret_range = 260
        self.guard_cd = 30.0
        self.guard_interval = 30.0
        self.attacked = False
        self.attack_timer = 0.0
        self.under_attack_radius = 400

        # вылазки
        self.raid_cd = 45.0
        self.raid_interval = 60.0
        self.raid_size = 3

    def get_rect(self):
        return self.core.get_rect()

    def core_rect(self):
        return self.core.get_rect()

    def take_damage(self, dmg):
        self.hp -= dmg
        self.core.hp = self.hp
        self.attacked = True
        self.attack_timer = 5.0
        if self.hp <= 0:
            self.hp = 0
            self.core.hp = 0
            self.alive = False
            self.core.alive = False

    def handle_click(self, world, mx, my, button):
        return False

    def _section_free(self, sx, sy, rr):
        if self.core.overlaps(sx, sy, rr):
            return False
        for s in self.sections:
            if s.overlaps(sx, sy, rr):
                return False
        return True

    def _try_place_section(self, stype):
        rr = 14
        for _ in range(30):
            angle = random.uniform(0, 6.283)
            dist = self.core.radius + rr + random.uniform(6, 40)
            sx = self.x + int(dist * random.uniform(0.7, 1.3) * math.cos(angle))
            sy = self.y + int(dist * random.uniform(0.7, 1.3) * math.sin(angle))
            if self._section_free(sx, sy, rr):
                self.sections.append(Section(stype, sx, sy, rr))
                return True
        return False

    def update(self, dt, world):
        if not self.alive:
            return

        # биомасса
        self.biomass += self.biomass_income * dt
        self.biomass -= self.biomass_upkeep * dt
        if self.biomass < 0:
            self.biomass = 0
            self.hp -= 5 * dt
            self.core.hp = self.hp
            if self.hp <= 0:
                self.hp = 0
                self.core.hp = 0
                self.alive = False
                self.core.alive = False

        # спавн
        self.spawn_cd -= dt
        if self.spawn_cd <= 0:
            self.spawn_cd = self.spawn_interval
            self._spawn(world)

        # рост
        self.grow_timer -= dt
        if self.grow_timer <= 0:
            self.grow_timer = self.grow_interval
            self._grow(world)

        # турели
        if "turret" in [s.type for s in self.sections]:
            self.turret_cd -= dt
            if self.turret_cd <= 0:
                self._turret_fire(world)

        # стражи
        self.guard_cd -= dt
        if self.guard_cd <= 0 and not self.is_swarm:
            self.guard_cd = self.guard_interval
            from game_objects.bugs.guard import Guard
            g = Guard(self.x + random.uniform(-30, 30),
                      self.y + random.uniform(-30, 30),
                      home_hive=self,
                      hp_mult=world.wave_mgr.hp_mult,
                      dmg_mult=world.wave_mgr.dmg_mult)
            world.bugs.append(g)

        # вылазки
        self.raid_cd -= dt
        if self.raid_cd <= 0 and not self.is_swarm:
            self.raid_cd = self.raid_interval
            self._start_raid(world)

        if self.attacked:
            self.attack_timer -= dt
            if self.attack_timer <= 0:
                self.attacked = False

    def _spawn(self, world):
        from game_objects.bugs.mini import Mini
        from game_objects.bugs.medium import MediumBug
        from game_objects.bugs.runner import Runner
        from game_objects.bugs.flyer import Flyer
        from game_objects.bugs.spitter import Spitter

        count = self.spawn_count
        if "spawner" in [s.type for s in self.sections]:
            count += 2

        for _ in range(count):
            bt = random.choice(self.bug_types)
            if bt == "medium":
                bug = MediumBug(hp_mult=world.wave_mgr.hp_mult,
                                dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "runner":
                bug = Runner(hp_mult=world.wave_mgr.hp_mult,
                             dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "flyer":
                bug = Flyer(hp_mult=world.wave_mgr.hp_mult,
                            dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "spitter":
                bug = Spitter(hp_mult=world.wave_mgr.hp_mult,
                              dmg_mult=world.wave_mgr.dmg_mult)
            else:
                bug = Mini(hp_mult=world.wave_mgr.hp_mult,
                           dmg_mult=world.wave_mgr.dmg_mult)
            bug.x = self.x + random.uniform(-40, 40)
            bug.y = self.y + random.uniform(-40, 40)
            world.bugs.append(bug)

    def _start_raid(self, world):
        from game_objects.bugs.mini import Mini
        from game_objects.bugs.medium import MediumBug
        from game_objects.bugs.runner import Runner
        from game_objects.bugs.flyer import Flyer
        from game_objects.bugs.spitter import Spitter

        count = self.raid_size + world.wave_mgr.wave // 2
        for _ in range(count):
            bt = random.choice(self.bug_types)
            if bt == "medium":
                bug = MediumBug(hp_mult=world.wave_mgr.hp_mult,
                                dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "runner":
                bug = Runner(hp_mult=world.wave_mgr.hp_mult,
                             dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "flyer":
                bug = Flyer(hp_mult=world.wave_mgr.hp_mult,
                            dmg_mult=world.wave_mgr.dmg_mult)
            elif bt == "spitter":
                bug = Spitter(hp_mult=world.wave_mgr.hp_mult,
                              dmg_mult=world.wave_mgr.dmg_mult)
            else:
                bug = Mini(hp_mult=world.wave_mgr.hp_mult,
                           dmg_mult=world.wave_mgr.dmg_mult)
            bug.x = self.x + random.uniform(-40, 40)
            bug.y = self.y + random.uniform(-40, 40)
            bug._reinforcing = True
            bug._reinforce_target = world.hq
            world.bugs.append(bug)

    def _grow(self, world):
        existing = [s.type for s in self.sections]
        candidates = []
        for s in SECTION_TYPES:
            if s in ("mutation", "upgrader") and s in existing:
                continue
            if s == "turret" and existing.count("turret") >= 3:
                continue
            candidates.append(s)
        if not candidates:
            return
        choice = random.choice(candidates)
        if not self._try_place_section(choice):
            return
        if choice == "mutation":
            if "medium" not in self.bug_types:
                self.bug_types.append("medium")
            elif "runner" not in self.bug_types:
                self.bug_types.append("runner")
            elif "flyer" not in self.bug_types:
                self.bug_types.append("flyer")
            elif "spitter" not in self.bug_types:
                self.bug_types.append("spitter")
        elif choice == "upgrader":
            self.max_hp += 400
            self.hp = min(self.max_hp, self.hp + 400)
            self.core.max_hp = self.max_hp
            self.core.hp = self.hp

    def _turret_fire(self, world):
        targets = (world.builders + world.diggers + world.riflemen
                   + world.antitanks + world.medicks
                   + world.heavies + world.snipers + world.jagers
                   + world.flamethrowers)
        nearest = None
        best = 1e9
        for t in targets:
            if not t.alive:
                continue
            d = ((self.x - t.x) ** 2 + (self.y - t.y) ** 2) ** 0.5
            if d < best and d <= self.turret_range:
                best = d
                nearest = t
        if nearest is not None:
            from game_objects.obstackles.bulet import Bullet
            world.bullets.append(Bullet(self.x, self.y, nearest,
                                        dmg=25, pierce=2))
            self.turret_cd = 1.2

    def grinder_tick(self, world, dt):
        if "grinder" not in [s.type for s in self.sections]:
            return
        for iron in world.irons:
            if iron.amount <= 0:
                continue
            d = ((self.x - iron.x) ** 2 + (self.y - iron.y) ** 2) ** 0.5
            if d <= 150:
                drain = 3 * dt
                taken = min(drain, iron.amount)
                iron.amount -= taken
                self.biomass += taken

    def draw(self, screen, camera):
        if self.is_swarm:
            self.core.draw(screen, camera, (140, 60, 100), (70, 20, 50))
        else:
            self.core.draw(screen, camera, (150, 50, 150), (80, 20, 80))

        for s in self.sections:
            sx, sy = camera.world_to_screen(s.x, s.y)
            pygame.draw.circle(screen, s.color(), (int(sx), int(sy)), s.r)
            pygame.draw.circle(screen, (20, 20, 20), (int(sx), int(sy)), s.r, 2)

        r = camera.apply(self.core.get_rect())
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 8, r.width, 4))
        if self.max_hp > 0:
            ratio = self.hp / self.max_hp
        else:
            ratio = 0
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 8, int(r.width * ratio), 4))

        if not self.is_swarm:
            pygame.draw.rect(screen, (60, 140, 60),
                             (r.x, r.bottom + 4, r.width, 3))
            bio_ratio = min(1, self.biomass / 200)
            pygame.draw.rect(screen, (120, 220, 120),
                             (r.x, r.bottom + 4, int(r.width * bio_ratio), 3))