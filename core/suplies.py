import pygame


class Supplies:

    def __init__(self):
        self.storage = 0
        self.boxes = []
        self.trucks = []
        self.workshops = []
        self.toolmakers = []
        self.suppliers = []
        self.max_storage = 1000

    def ammo_consumption(self, unit):

        name = type(unit).__name__
        if name == "Rifleman":
            return 1
        if name == "AntiTank":
            return 3
        if name == "Heavy":
            return 5
        if name == "Sniper":
            return 2
        if name == "Jager":
            return 4
        if name == "Flamethrower":
            return 6
        if name == "Tower":
            return 2
        return 0

    def init_unit_ammo(self, unit):

        if not hasattr(unit, "ammo"):
            name = type(unit).__name__
            if name == "Rifleman":
                unit.ammo = 40
                unit.max_ammo = 40
            elif name == "AntiTank":
                unit.ammo = 12
                unit.max_ammo = 12
            elif name == "Heavy":
                unit.ammo = 30
                unit.max_ammo = 30
            elif name == "Sniper":
                unit.ammo = 20
                unit.max_ammo = 20
            elif name == "Jager":
                unit.ammo = 50
                unit.max_ammo = 50
            elif name == "Flamethrower":
                unit.ammo = 25
                unit.max_ammo = 25
            else:
                unit.ammo = 0
                unit.max_ammo = 0

    def can_shoot(self, unit):

        cost = self.ammo_consumption(unit)
        if cost <= 0:
            return True
        return getattr(unit, "ammo", 0) >= cost

    def consume(self, unit):

        cost = self.ammo_consumption(unit)
        if cost > 0 and getattr(unit, "ammo", 0) > 0:
            unit.ammo = max(0, unit.ammo - cost)

    def reload_unit(self, unit, amount):

        if not hasattr(unit, "max_ammo"):
            return
        if unit.max_ammo <= 0:
            return
        need = unit.max_ammo - unit.ammo
        take = min(need, amount)
        unit.ammo += take
        return take

    def add_to_storage(self, amount):
        self.storage = min(self.max_storage, self.storage + amount)

    def take_from_storage(self, amount):
        take = min(self.storage, amount)
        self.storage -= take
        return take

    def fill_boxes(self, units_to_refill):

        for box in self.boxes:
            if not box.alive or box.ammo <= 0:
                continue

            for u in units_to_refill:
                if not u.alive:
                    continue
                if not hasattr(u, "max_ammo"):
                    continue
                if u.ammo >= u.max_ammo:
                    continue
                d = ((u.x - box.x) ** 2 + (u.y - box.y) ** 2) ** 0.5
                if d <= 100:
                    take = min(box.ammo, u.max_ammo - u.ammo)
                    u.ammo += take
                    box.ammo -= take

    def update(self, dt, world):

        for u in world.all_units():
            if hasattr(u, "ammo") is False:
                self.init_unit_ammo(u)

        soldiers = (world.riflemen + world.antitanks + world.heavies
                    + world.snipers + world.jagers + world.flamethrowers)
        self.fill_boxes(soldiers)

        for truck in world.trucks:
            if not truck.alive:
                continue

            for box in world.ammo_boxes:
                if not box.alive:
                    continue
                d = ((truck.x - box.x) ** 2 + (truck.y - box.y) ** 2) ** 0.5
                if d <= 80 and truck.ammo > 0 and box.ammo < box.max_ammo:
                    take = min(10, truck.ammo, box.max_ammo - box.ammo)
                    truck.ammo -= take
                    box.ammo += take