from game_objects.iron import spawn_random_iron
from game_objects.infantry.builder import Builder
from game_objects.buildings.barracks import Barracks
from game_objects.buildings.hq import HQ
from game_objects.hive.hive import Hive
from core.wave_manager import WaveManager
from core.tech import TechTree
from core.supplies import Supplies
from settings import MWidth, MHeight


class InitMixin:
    def __init__(self, screen_size, difficulty=None, effects=None):
        self.difficulty = difficulty
        self.effects = effects
        start = difficulty.start_iron if difficulty else 50
        self.iron_count = start
        self.crystal_count = 0
        self.irons = spawn_random_iron(2000)
        self.crystals = []
        self.bugs = []
        self.riflemen = []
        self.builders = [Builder(300, 400), Builder(340, 400)]
        self.diggers = []
        self.antitanks = []
        self.medicks = []
        self.heavies = []
        self.snipers = []
        self.jagers = []
        self.flamethrowers = []
        self.toolmakers = []
        self.suppliers = []
        self.trucks = []
        self.barracks = [Barracks(500, 400)]
        self.walls = []
        self.warehouses = []
        self.houses = []
        self.towers = []
        self.workshops = []
        self.hangars = []
        self.ammo_boxes = []
        self.blueprints = []
        self.rocks = []
        self.hq = HQ(600, 500)
        self.hive = Hive(MWidth // 2, MHeight // 2, is_swarm=False)
        self.swarm_hives = []
        self.swarm_timer = 120.0
        self.bullets = []
        self.wave_mgr = WaveManager()
        if difficulty:
            self.wave_mgr.hp_bonus = difficulty.wave_hp
            self.wave_mgr.dmg_bonus = difficulty.wave_dmg
        self.tech = TechTree()
        self.supplies = Supplies()
        self.supplies.storage = 100
        self.dmg_bonus = 1.0
        self.hp_bonus = 1.0
        self.gather_bonus = 1
        self.pop_limit = 15
        self.placing = None
        self.build_costs = {"barracks": 30, "wall": 10, "warehouse": 40,
                            "house": 25, "tower": 35,
                            "workshop": 50, "hangar": 80,
                            "ammo_box": 20}
        self.kills = 0
        self.waves_survived = 0
        self._last_wave = 0
        self._matka_killed = False
        self._titan_killed = False