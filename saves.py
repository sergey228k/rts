import json
import os
from settings import SAVE_DIR


def _obj_dict(obj, keys):
    return {k: getattr(obj, k) for k in keys if hasattr(obj, k)}


def save_world(world, filename="save1.json"):
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)
    data = {
        "iron_count": world.iron_count,
        "crystal_count": world.crystal_count,
        "dmg_bonus": world.dmg_bonus,
        "hp_bonus": world.hp_bonus,
        "gather_bonus": world.gather_bonus,
        "wave": {
            "wave": world.wave_mgr.wave,
            "timer": world.wave_mgr.timer,
            "between": world.wave_mgr.between,
            "active": world.wave_mgr.active,
            "to_spawn": world.wave_mgr.to_spawn,
            "spawned": world.wave_mgr.spawned,
            "hp_mult": world.wave_mgr.hp_mult,
            "dmg_mult": world.wave_mgr.dmg_mult,
        },
        "tech": {
            "dmg_up": world.tech.dmg_up,
            "hp_up": world.tech.hp_up,
            "gather_up": world.tech.gather_up,
            "unlock_antitank": world.tech.unlock_antitank,
            "unlock_medick": world.tech.unlock_medick,
        },
        "supplies": {
            "storage": world.supplies.storage,
        },
        "hq": {"x": world.hq.x, "y": world.hq.y,
               "hp": world.hq.hp, "max_hp": world.hq.max_hp},
        "irons": [{"x": i.x, "y": i.y, "amount": i.amount}
                  for i in world.irons],
        "crystals": [{"x": c.x, "y": c.y, "amount": c.amount,
                      "life": c.life} for c in world.crystals],
        "builders": [_obj_dict(b, ["x", "y", "hp"]) for b in world.builders],
        "diggers": [_obj_dict(d, ["x", "y", "hp"]) for d in world.diggers],
        "riflemen": [_obj_dict(r, ["x", "y", "hp"]) for r in world.riflemen],
        "antitanks": [_obj_dict(a, ["x", "y", "hp"])
                      for a in world.antitanks],
        "medicks": [_obj_dict(m, ["x", "y", "hp"]) for m in world.medicks],
        "heavies": [_obj_dict(h, ["x", "y", "hp"]) for h in world.heavies],
        "snipers": [_obj_dict(s, ["x", "y", "hp"]) for s in world.snipers],
        "jagers": [_obj_dict(j, ["x", "y", "hp"]) for j in world.jagers],
        "flamethrowers": [_obj_dict(f, ["x", "y", "hp"])
                          for f in world.flamethrowers],
        "toolmakers": [_obj_dict(t, ["x", "y", "hp"])
                       for t in world.toolmakers],
        "suppliers": [_obj_dict(s, ["x", "y", "hp"])
                      for s in world.suppliers],
        "barracks": [{"x": b.x, "y": b.y, "hp": b.hp,
                      "menu_open": b.menu_open,
                      "produce_item": b.produce_item}
                     for b in world.barracks],
        "walls": [_obj_dict(w, ["x", "y", "hp"]) for w in world.walls],
        "warehouses": [_obj_dict(w, ["x", "y", "hp"])
                       for w in world.warehouses],
        "houses": [_obj_dict(h, ["x", "y", "hp"]) for h in world.houses],
        "towers": [_obj_dict(t, ["x", "y", "hp"]) for t in world.towers],
        "workshops": [{"x": w.x, "y": w.y, "hp": w.hp,
                       "order": w.order,
                       "ammo_stored": w.ammo_stored}
                      for w in world.workshops],
        "hangars": [_obj_dict(h, ["x", "y", "hp"])
                    for h in world.hangars],
        "ammo_boxes": [_obj_dict(b, ["x", "y", "hp", "ammo"])
                       for b in world.ammo_boxes],
        "trucks": [_obj_dict(t, ["x", "y", "hp", "ammo"])
                   for t in world.trucks],
        "rocks": [_obj_dict(r, ["x", "y", "size"]) for r in world.rocks],
        "hive": {"x": world.hive.x, "y": world.hive.y,
                 "hp": world.hive.hp,
                 "max_hp": world.hive.max_hp,
                 "biomass": world.hive.biomass,
                 "bug_types": world.hive.bug_types,
                 "sections": [{"type": s.type, "x": s.x, "y": s.y, "r": s.r}
                              for s in world.hive.sections]},
        "swarm_hives": [{"x": h.x, "y": h.y, "hp": h.hp,
                         "max_hp": h.max_hp}
                        for h in world.swarm_hives],
        "bugs": [{"x": b.x, "y": b.y, "hp": b.hp, "dmg": b.dmg,
                  "size": b.size, "type": type(b).__name__}
                 for b in world.bugs],
    }
    path = os.path.join(SAVE_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def load_world(world, filename="save1.json"):
    path = os.path.join(SAVE_DIR, filename)
    if not os.path.exists(path):
        return False
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    from game_objects.iron import Iron
    from game_objects.crystal import Crystal
    from game_objects.infantry.builder import Builder
    from game_objects.infantry.digger import Digger
    from game_objects.infantry.rifleman import Rifleman
    from game_objects.infantry.antitank import AntiTank
    from game_objects.infantry.medick import Medick
    from game_objects.infantry.heavy import Heavy
    from game_objects.infantry.sniper import Sniper
    from game_objects.infantry.jager import Jager
    from game_objects.infantry.flamethrower import Flamethrower
    from game_objects.infantry.toolmaker import Toolmaker
    from game_objects.infantry.supplier import Supplier
    from game_objects.buildings.barracks import Barracks
    from game_objects.buildings.wall import Wall
    from game_objects.buildings.warehouse import Warehouse
    from game_objects.buildings.house import House
    from game_objects.buildings.tower import Tower
    from game_objects.buildings.workshop import Workshop
    from game_objects.buildings.hangar import Hangar
    from game_objects.ammo_box import AmmoBox
    from game_objects.vehicle.supply_truck import SupplyTruck
    from game_objects.obstackles.rock import Rock
    from game_objects.hive.hive import Hive
    from game_objects.bugs.mini import Mini
    from game_objects.bugs.medium import MediumBug
    from game_objects.bugs.runner import Runner
    from game_objects.bugs.siege import Siege
    from game_objects.bugs.coward import Coward
    from game_objects.bugs.flyer import Flyer
    from game_objects.bugs.spitter import Spitter
    from game_objects.bugs.guard import Guard
    from game_objects.bugs.matka import Matka
    from game_objects.bugs.titan import Titan

    world.iron_count = data["iron_count"]
    world.crystal_count = data.get("crystal_count", 0)
    world.dmg_bonus = data.get("dmg_bonus", 1.0)
    world.hp_bonus = data.get("hp_bonus", 1.0)
    world.gather_bonus = data.get("gather_bonus", 1)

    s = data.get("supplies", {})
    world.supplies.storage = s.get("storage", 0)

    w = data["wave"]
    world.wave_mgr.wave = w["wave"]
    world.wave_mgr.timer = w["timer"]
    world.wave_mgr.between = w["between"]
    world.wave_mgr.active = w["active"]
    world.wave_mgr.to_spawn = w["to_spawn"]
    world.wave_mgr.spawned = w["spawned"]
    world.wave_mgr.hp_mult = w["hp_mult"]
    world.wave_mgr.dmg_mult = w["dmg_mult"]
    world.wave_mgr.spawn_timer = 0

    t = data.get("tech", {})
    for k in ("dmg_up", "hp_up", "gather_up",
              "unlock_antitank", "unlock_medick"):
        setattr(world.tech, k, t.get(k, False))

    h = data.get("hq")
    if h:
        world.hq.x = h["x"]
        world.hq.y = h["y"]
        world.hq.hp = h["hp"]
        world.hq.max_hp = h["max_hp"]
        world.hq.alive = world.hq.hp > 0

    world.irons = []
    for d in data.get("irons", []):
        iron = Iron(d["x"], d["y"])
        iron.amount = d["amount"]
        world.irons.append(iron)

    world.crystals = []
    for d in data.get("crystals", []):
        c = Crystal(d["x"], d["y"])
        c.amount = d["amount"]
        c.life = d.get("life", 60)
        world.crystals.append(c)

    def make(cls, d):
        o = cls(d["x"], d["y"])
        o.hp = d["hp"]
        return o

    world.builders = [make(Builder, d) for d in data.get("builders", [])]
    world.diggers = [make(Digger, d) for d in data.get("diggers", [])]
    world.riflemen = [make(Rifleman, d) for d in data.get("riflemen", [])]
    world.antitanks = [make(AntiTank, d) for d in data.get("antitanks", [])]
    world.medicks = [make(Medick, d) for d in data.get("medicks", [])]
    world.heavies = [make(Heavy, d) for d in data.get("heavies", [])]
    world.snipers = [make(Sniper, d) for d in data.get("snipers", [])]
    world.jagers = [make(Jager, d) for d in data.get("jagers", [])]
    world.flamethrowers = [make(Flamethrower, d)
                           for d in data.get("flamethrowers", [])]
    world.toolmakers = [make(Toolmaker, d)
                        for d in data.get("toolmakers", [])]
    world.suppliers = [make(Supplier, d)
                       for d in data.get("suppliers", [])]
    world.walls = [make(Wall, d) for d in data.get("walls", [])]
    world.warehouses = [make(Warehouse, d)
                        for d in data.get("warehouses", [])]
    world.houses = [make(House, d) for d in data.get("houses", [])]
    world.towers = [make(Tower, d) for d in data.get("towers", [])]

    world.barracks = []
    for d in data.get("barracks", []):
        b = Barracks(d["x"], d["y"])
        b.hp = d["hp"]
        b.menu_open = d.get("menu_open", False)
        b.produce_item = d.get("produce_item", None)
        world.barracks.append(b)

    world.workshops = []
    for d in data.get("workshops", []):
        ws = Workshop(d["x"], d["y"])
        ws.hp = d["hp"]
        ws.order = d.get("order", 0)
        ws.ammo_stored = d.get("ammo_stored", 0)
        world.workshops.append(ws)

    world.hangars = [make(Hangar, d) for d in data.get("hangars", [])]

    world.ammo_boxes = []
    for d in data.get("ammo_boxes", []):
        ab = AmmoBox(d["x"], d["y"])
        ab.hp = d["hp"]
        ab.ammo = d.get("ammo", 0)
        world.ammo_boxes.append(ab)

    world.trucks = []
    for d in data.get("trucks", []):
        tr = SupplyTruck(d["x"], d["y"])
        tr.hp = d["hp"]
        tr.ammo = d.get("ammo", 0)
        world.trucks.append(tr)

    world.rocks = []
    for d in data.get("rocks", []):
        world.rocks.append(Rock(d["x"], d["y"], d.get("size", 50)))

    h = data.get("hive")
    if h:
        world.hive.x = h["x"]
        world.hive.y = h["y"]
        world.hive.hp = h["hp"]
        world.hive.max_hp = h["max_hp"]
        world.hive.biomass = h.get("biomass", 50.0)
        world.hive.bug_types = h.get("bug_types", ["mini"])
        world.hive.alive = world.hive.hp > 0
        world.hive.core.x = h["x"]
        world.hive.core.y = h["y"]
        world.hive.core.hp = h["hp"]
        world.hive.core.max_hp = h["max_hp"]
        world.hive.core.alive = world.hive.hp > 0
        from game_objects.hive.sections import Section
        world.hive.sections = []
        for sd in h.get("sections", []):
            world.hive.sections.append(
                Section(sd["type"], sd["x"], sd["y"], sd.get("r", 14)))

    world.swarm_hives = []
    for d in data.get("swarm_hives", []):
        sh = Hive(d["x"], d["y"], is_swarm=True)
        sh.hp = d["hp"]
        sh.max_hp = d["max_hp"]
        sh.alive = sh.hp > 0
        sh.core.hp = sh.hp
        sh.core.max_hp = sh.max_hp
        sh.core.alive = sh.hp > 0
        world.swarm_hives.append(sh)

    type_map = {
        "Mini": Mini, "MediumBug": MediumBug, "Runner": Runner,
        "Siege": Siege, "Coward": Coward, "Flyer": Flyer,
        "Spitter": Spitter, "Guard": Guard,
        "Matka": Matka, "Titan": Titan,
    }
    world.bugs = []
    for d in data.get("bugs", []):
        cls = type_map.get(d.get("type", "Mini"), Mini)
        bug = cls(d["x"], d["y"])
        bug.hp = d["hp"]
        bug.dmg = d["dmg"]
        world.bugs.append(bug)

    world.bullets = []
    world.placing = None
    return True