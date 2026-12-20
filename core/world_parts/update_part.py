import random
from game_objects.crystal import spawn_crystal
from game_objects.hive.hive import Hive
from game_objects.infantry.jager import Jager
from game_objects.infantry.flamethrower import Flamethrower
from core.combat import calc_damage
from settings import MWidth, MHeight


class UpdateMixin:
    def update(self, dt):
        # волны
        self.wave_mgr.update(dt, self.bugs, self)
        if self.wave_mgr.wave > self._last_wave:
            if self._last_wave > 0:
                self.waves_survived += 1
            self._last_wave = self.wave_mgr.wave

        # улей
        self.hive.update(dt, self)
        self.hive.grinder_tick(self, dt)
        for h in self.swarm_hives:
            h.update(dt, self)
            h.grinder_tick(self, dt)
        self.swarm_hives = [h for h in self.swarm_hives if h.alive]

        # роевые ульи
        self.swarm_timer -= dt
        if self.swarm_timer <= 0:
            self.swarm_timer = 120.0
            self._spawn_swarm_hive()

        # юниты
        for b in self.builders:
            b.update(dt, self)
        for d in self.diggers:
            d.update(dt, self)
        for rm in self.riflemen:
            rm.update(dt, self.bugs, self.bullets, self)
        for at in self.antitanks:
            at.update(dt, self.bugs, self.bullets, self)
        for md in self.medicks:
            md.update(dt, self)
        for hv in self.heavies:
            hv.update(dt, self.bugs, self.bullets, self)
        for sn in self.snipers:
            sn.update(dt, self.bugs, self.bullets, self)
        for jg in self.jagers:
            jg.update(dt, self.bugs, self.bullets, self)
        for fm in self.flamethrowers:
            fm.update(dt, self.bugs, self.bullets, self)
        for tm in self.toolmakers:
            tm.update(dt, self)
        for sp in self.suppliers:
            sp.update(dt, self)

        # постройки
        for bar in self.barracks:
            bar.update(dt, self)
        for tw in self.towers:
            tw.update(dt, self)
        for w in self.workshops:
            w.update(dt, self)
        for h in self.hangars:
            h.update(dt, self)
        for box in self.ammo_boxes:
            box.update(dt, self)

        # припасы
        self.supplies.update(dt, self)

        # шаблоны
        for bp in self.blueprints:
            if bp.builder is None or not bp.builder.alive:
                for b in self.builders:
                    if b.alive and b.build_order is None:
                        bp.builder = b
                        b.order_build(bp.x, bp.y)
                        break
            if bp.builder is not None and bp.builder.alive:
                d = ((bp.builder.x - bp.x) ** 2
                     + (bp.builder.y - bp.y) ** 2) ** 0.5
                if d < 30:
                    bp.progress += dt / 3.0
                    if bp.progress >= 1:
                        self._spawn_blueprint(bp)
                        bp.alive = False
                        if bp.builder is not None:
                            bp.builder.build_order = None
                            bp.builder.target = None

        self.blueprints = [bp for bp in self.blueprints if bp.alive]

        # кристаллы
        for c in self.crystals:
            c.update(dt)
        self.crystals = [c for c in self.crystals if c.alive]

        # коллизии
        buildings = (self.barracks + self.walls + self.warehouses
                     + self.houses + self.towers + self.workshops
                     + self.hangars + self.ammo_boxes + [self.hq, self.hive])
        for u in self.all_units():
            self._push_out_of(u, buildings)
            self._push_out_of(u, self.rocks)
        self._resolve_unit_collisions()

        # жуки
        targets = (self.all_units() + self.barracks + self.walls
                   + self.warehouses + self.houses + self.towers
                   + self.workshops + self.hangars + self.ammo_boxes
                   + [self.hq, self.hive] + self.swarm_hives)
        bugs_before = len(self.bugs)

        for hive in [self.hive] + self.swarm_hives:
            if hive.attacked:
                for bug in self.bugs:
                    if getattr(bug, "_reinforcing", False):
                        continue
                    if getattr(bug, "home_hive", None) == hive:
                        continue
                    bug._reinforcing = True
                    bug._reinforce_target = hive

        for bug in self.bugs:
            tgt = getattr(bug, "_reinforce_target", None)
            if tgt is not None and tgt.alive:
                dx = tgt.x - bug.x
                dy = tgt.y - bug.y
                dist = (dx * dx + dy * dy) ** 0.5
                if dist > 40:
                    bug.x += dx / dist * bug.speed * dt
                    bug.y += dy / dist * bug.speed * dt
                continue
            elif tgt is not None and not tgt.alive:
                bug._reinforce_target = None
                bug._reinforcing = False
            try:
                if hasattr(bug, "spawn_cd"):
                    bug.update(dt, targets, self.hq, self)
                else:
                    bug.update(dt, targets, self.hq)
            except TypeError:
                try:
                    bug.update(dt, targets)
                except TypeError:
                    pass
            self._push_out_of(bug, self.rocks)

        # Матка → Джагер
        if not self._matka_killed:
            for b in self.bugs:
                if not b.alive and type(b).__name__ == "Matka":
                    self._matka_killed = True
                    self.jagers.append(Jager(self.hq.x, self.hq.y + 100))
                    break

        # Титан → Огнемётчик
        if not self._titan_killed:
            for b in self.bugs:
                if not b.alive and type(b).__name__ == "Titan":
                    self._titan_killed = True
                    self.flamethrowers.append(
                        Flamethrower(self.hq.x, self.hq.y - 100))
                    break

        # пули
        for p in self.bullets:
            p.life -= dt
            if p.target is None or not p.target.alive:
                p.alive = False
                continue
            dx = p.target.x - p.x
            dy = p.target.y - p.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 8:
                armor = getattr(p.target, "armor", 0)
                dmg = calc_damage(p.damage, p.pierce, armor)
                p.target.take_damage(dmg)
                if self.effects:
                    self.effects.add_damage(p.target.x, p.target.y, dmg)
                p.alive = False
                continue
            p.x += dx / dist * p.speed * dt
            p.y += dy / dist * p.speed * dt
            if p.life <= 0:
                p.alive = False

        # эффекты + кристаллы
        for b in self.bugs:
            if not b.alive:
                if self.effects:
                    self.effects.add_explosion(b.x, b.y, (140, 60, 140))
                if random.random() < 0.4:
                    self.crystals.append(spawn_crystal(b.x, b.y))

        # чистка
        self.bugs = [b for b in self.bugs if b.alive]
        self.builders = [b for b in self.builders if b.alive]
        self.diggers = [d for d in self.diggers if d.alive]
        self.riflemen = [r for r in self.riflemen if r.alive]
        self.antitanks = [a for a in self.antitanks if a.alive]
        self.medicks = [m for m in self.medicks if m.alive]
        self.heavies = [h for h in self.heavies if h.alive]
        self.snipers = [s for s in self.snipers if s.alive]
        self.jagers = [j for j in self.jagers if j.alive]
        self.flamethrowers = [f for f in self.flamethrowers if f.alive]
        self.toolmakers = [t for t in self.toolmakers if t.alive]
        self.suppliers = [s for s in self.suppliers if s.alive]
        self.barracks = [b for b in self.barracks if b.alive]
        self.walls = [w for w in self.walls if w.alive]
        self.warehouses = [w for w in self.warehouses if w.alive]
        self.houses = [h for h in self.houses if h.alive]
        self.towers = [t for t in self.towers if t.alive]
        self.workshops = [w for w in self.workshops if w.alive]
        self.hangars = [h for h in self.hangars if h.alive]
        self.ammo_boxes = [b for b in self.ammo_boxes if b.alive]
        self.trucks = [t for t in self.trucks if t.alive]
        self.bullets = [p for p in self.bullets if p.alive]

        self.kills += max(0, bugs_before - len(self.bugs))
        houses = sum(h.pop_bonus for h in self.houses if h.alive)
        self.pop_limit = 15 + houses

    def _spawn_blueprint(self, bp):
        if bp.kind == "barracks":
            self.spawn_barracks(bp.x, bp.y)
        elif bp.kind == "wall":
            self.spawn_wall(bp.x, bp.y)
        elif bp.kind == "warehouse":
            self.spawn_warehouse(bp.x, bp.y)
        elif bp.kind == "house":
            self.spawn_house(bp.x, bp.y)
        elif bp.kind == "tower":
            self.spawn_tower(bp.x, bp.y)
        elif bp.kind == "workshop":
            self.spawn_workshop(bp.x, bp.y)
        elif bp.kind == "hangar":
            self.spawn_hangar(bp.x, bp.y)
        elif bp.kind == "ammo_box":
            self.spawn_ammo_box(bp.x, bp.y)

    def _spawn_swarm_hive(self):
        for _ in range(20):
            x = random.randint(500, MWidth - 500)
            y = random.randint(500, MHeight - 500)
            if ((x - self.hq.x) ** 2 + (y - self.hq.y) ** 2) ** 0.5 > 1000:
                self.swarm_hives.append(Hive(x, y, is_swarm=True))
                return