from core.world_parts.init_part import InitMixin
from core.world_parts.units_part import UnitsMixin
from core.world_parts.buildings_part import BuildingsMixin
from core.world_parts.click_part import ClickMixin
from core.world_parts.update_part import UpdateMixin
from core.world_parts.draw_part import DrawMixin
from core.world_parts.helpers_part import HelpersMixin


class World(InitMixin, UnitsMixin, BuildingsMixin,
            ClickMixin, UpdateMixin, DrawMixin, HelpersMixin):
    pass