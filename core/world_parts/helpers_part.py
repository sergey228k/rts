import pygame


class HelpersMixin:
    def snap_to_grid(self, mx, my, grid=50):
        return (round(mx / grid) * grid, round(my / grid) * grid)

    def iron_at(self, mx, my, radius=18):
        for iron in self.irons:
            d = ((iron.x - mx) ** 2 + (iron.y - my) ** 2) ** 0.5
            if d <= radius and iron.amount > 0:
                return iron
        return None

    def _push_out_of(self, unit, obstacles):
        for b in obstacles:
            if not b.alive:
                continue
            r = b.get_rect()
            ur = unit.get_rect()
            if r.colliderect(ur):
                dl = ur.right - r.left
                dr = r.right - ur.left
                dt_ = ur.bottom - r.top
                db = r.bottom - ur.top
                m = min(dl, dr, dt_, db)
                if m == dl:
                    unit.x -= dl
                elif m == dr:
                    unit.x += dr
                elif m == dt_:
                    unit.y -= dt_
                else:
                    unit.y += db

    def _resolve_unit_collisions(self):
        units = self.all_units()
        for i in range(len(units)):
            a = units[i]
            if not a.alive:
                continue
            for j in range(i + 1, len(units)):
                b = units[j]
                if not b.alive:
                    continue
                dx = b.x - a.x
                dy = b.y - a.y
                d = (dx * dx + dy * dy) ** 0.5
                min_dist = (a.size + b.size) * 0.6
                if d < min_dist and d > 0.01:
                    push = (min_dist - d) / 2
                    nx = dx / d
                    ny = dy / d
                    a.x -= nx * push
                    a.y -= ny * push
                    b.x += nx * push
                    b.y += ny * push