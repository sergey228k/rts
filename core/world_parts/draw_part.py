import pygame


class DrawMixin:
    def draw(self, screen, camera):
        for rock in self.rocks:
            rock.draw(screen, camera)
        for iron in self.irons:
            iron.draw(screen, camera)
        for c in self.crystals:
            c.draw(screen, camera)
        for bp in self.blueprints:
            bp.draw(screen, camera)
        for w in self.warehouses:
            w.draw(screen, camera)
        for w in self.walls:
            w.draw(screen, camera)
        for h in self.houses:
            h.draw(screen, camera)
        for t in self.towers:
            t.draw(screen, camera)
        for w in self.workshops:
            w.draw(screen, camera)
        for h in self.hangars:
            h.draw(screen, camera)
        for b in self.ammo_boxes:
            b.draw(screen, camera)
        self.hq.draw(screen, camera)
        self.hive.draw(screen, camera)
        for h in self.swarm_hives:
            h.draw(screen, camera)
        for bar in self.barracks:
            bar.draw(screen, camera)
        for t in self.trucks:
            t.draw(screen, camera)
        for b in self.builders:
            b.draw(screen, camera)
        for d in self.diggers:
            d.draw(screen, camera)
        for rm in self.riflemen:
            rm.draw(screen, camera)
        for at in self.antitanks:
            at.draw(screen, camera)
        for md in self.medicks:
            md.draw(screen, camera)
        for hv in self.heavies:
            hv.draw(screen, camera)
        for sn in self.snipers:
            sn.draw(screen, camera)
        for jg in self.jagers:
            jg.draw(screen, camera)
        for fm in self.flamethrowers:
            fm.draw(screen, camera)
        for tm in self.toolmakers:
            tm.draw(screen, camera)
        for sp in self.suppliers:
            sp.draw(screen, camera)
        for bug in self.bugs:
            bug.draw(screen, camera)
        for p in self.bullets:
            sx, sy = camera.world_to_screen(p.x, p.y)
            pygame.draw.circle(screen, (255, 240, 100),
                               (int(sx), int(sy)), 3)

        # полоска патронов над солдатами
        for u in (self.riflemen + self.antitanks + self.heavies
                  + self.snipers + self.jagers + self.flamethrowers):
            if not u.alive:
                continue
            if not hasattr(u, "ammo"):
                continue
            if getattr(u, "max_ammo", 0) <= 0:
                continue
            r = camera.apply(u.get_rect())
            ratio = u.ammo / u.max_ammo
            pygame.draw.rect(screen, (80, 80, 80),
                             (r.x, r.y - 9, r.width, 2))
            pygame.draw.rect(screen, (240, 220, 60),
                             (r.x, r.y - 9, int(r.width * ratio), 2))