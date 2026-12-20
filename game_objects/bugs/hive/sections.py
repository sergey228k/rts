SECTION_TYPES = ["mutation", "spawner", "upgrader", "turret", "grinder"]

SECTION_COLORS = {
    "mutation": (200, 200, 60),
    "spawner":  (200, 100, 100),
    "upgrader": (100, 200, 100),
    "turret":   (100, 100, 200),
    "grinder":  (180, 180, 180),
}


class Section:
    """Один отсек улья: тип, позиция, радиус."""

    def __init__(self, stype, x, y, r=14):
        self.type = stype
        self.x = x
        self.y = y
        self.r = r

    def overlaps(self, other_x, other_y, other_r):
        dx = self.x - other_x
        dy = self.y - other_y
        return (dx * dx + dy * dy) <= (self.r + other_r) ** 2

    def color(self):
        return SECTION_COLORS.get(self.type, (255, 255, 255))