from game_objects.infantry.rifleman import Rifleman
from game_objects.infantry.builder import Builder
from game_objects.infantry.digger import Digger
from game_objects.infantry.antitank import AntiTank
from game_objects.infantry.medick import Medick
from game_objects.infantry.heavy import Heavy
from game_objects.infantry.sniper import Sniper
from game_objects.infantry.toolmaker import Toolmaker
from game_objects.infantry.supplier import Supplier


class UnitsMixin:
    def population(self):
        return (len(self.builders) + len(self.diggers) + len(self.riflemen)
                + len(self.antitanks) + len(self.medicks)
                + len(self.heavies) + len(self.snipers)
                + len(self.jagers) + len(self.flamethrowers)
                + len(self.toolmakers) + len(self.suppliers))

    def can_recruit(self):
        return self.population() < self.pop_limit

    def all_units(self):
        return (self.builders + self.diggers + self.riflemen
                + self.antitanks + self.medicks
                + self.heavies + self.snipers
                + self.jagers + self.flamethrowers
                + self.toolmakers + self.suppliers)

    def clear_selection(self):
        for u in self.all_units():
            u.selected = False

    def spawn_from_barracks(self, rid, x, y):
        if not self.can_recruit():
            return
        if rid == "builder":
            self.builders.append(Builder(x, y))
        elif rid == "soldier":
            self.riflemen.append(Rifleman(x, y))
        elif rid == "digger":
            self.diggers.append(Digger(x, y))
        elif rid == "antitank":
            self.antitanks.append(AntiTank(x, y))
        elif rid == "medick":
            self.medicks.append(Medick(x, y))
        elif rid == "heavy":
            self.heavies.append(Heavy(x, y))
        elif rid == "sniper":
            self.snipers.append(Sniper(x, y))
        elif rid == "toolmaker":
            self.toolmakers.append(Toolmaker(x, y))
        elif rid == "supplier":
            self.suppliers.append(Supplier(x, y))