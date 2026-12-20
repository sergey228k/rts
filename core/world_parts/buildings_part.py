from game_objects.buildings.barracks import Barracks
from game_objects.buildings.wall import Wall
from game_objects.buildings.warehouse import Warehouse
from game_objects.buildings.house import House
from game_objects.buildings.tower import Tower
from game_objects.buildings.workshop import Workshop
from game_objects.buildings.hangar import Hangar
from game_objects.ammo_box import AmmoBox


class BuildingsMixin:
    def spawn_barracks(self, x, y):
        self.barracks.append(Barracks(x, y))

    def spawn_wall(self, x, y):
        self.walls.append(Wall(x, y))

    def spawn_warehouse(self, x, y):
        self.warehouses.append(Warehouse(x, y))

    def spawn_house(self, x, y):
        self.houses.append(House(x, y))

    def spawn_tower(self, x, y):
        self.towers.append(Tower(x, y))

    def spawn_workshop(self, x, y):
        self.workshops.append(Workshop(x, y))

    def spawn_hangar(self, x, y):
        self.hangars.append(Hangar(x, y))

    def spawn_ammo_box(self, x, y):
        self.ammo_boxes.append(AmmoBox(x, y))