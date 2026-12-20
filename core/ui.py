import pygame


class UI:
    def __init__(self, screen_size):
        self.screen_w, self.screen_h = screen_size
        self.font = pygame.font.SysFont("arial", 18)
        self.font_big = pygame.font.SysFont("arial", 20)

        self.build_buttons = [
            ("barracks",  "Казарма", 30),
            ("wall",      "Стена",   10),
            ("warehouse", "Склад",   40),
            ("house",     "Дом",     25),
            ("tower",     "Башня",   35),
            ("workshop",  "Мастерская", 50),
            ("hangar",    "Ангар",   80),
            ("ammo_box",  "Ящик",    20),
        ]
        self.bw = 150
        self.bh = 46
        self.bx = 10
        self.by = self.screen_h - self.bh - 10

    def build_button_rect(self, index):
        return pygame.Rect(self.bx,
                           self.by - index * (self.bh + 6),
                           self.bw, self.bh)

    def recruit_button_rect(self, index, count):
        bw, bh = 180, 36
        bx = self.screen_w - 200 - bw - 20
        by = self.screen_h - 200 - (bh + 8) * (count - index) - 20
        return pygame.Rect(bx, by, bw, bh)

    def tech_button_rect(self, index):
        bw, bh = 240, 32
        bx = self.screen_w - bw - 20
        by = 10 + index * (bh + 6)
        return pygame.Rect(bx, by, bw, bh)

    def workshop_button_rect(self, index):
        bw, bh = 180, 32
        bx = self.screen_w - 200 - bw - 20
        by = 200 + index * (bh + 6)
        return pygame.Rect(bx, by, bw, bh)

    def hangar_button_rect(self, index):
        bw, bh = 180, 32
        bx = self.screen_w - 200 - bw - 20
        by = 300 + index * (bh + 6)
        return pygame.Rect(bx, by, bw, bh)

    def _recruits_for(self, bar, world):
        items = list(bar.recruits)
        if world.tech.unlock_antitank:
            items.append(("antitank", "Противотанк.", 60, 4.0))
        if world.tech.unlock_medick:
            items.append(("medick",   "Медик",       50, 3.0))
        if world.tech.unlock_heavy:
            items.append(("heavy",    "Тяжёлый",    100, 5.0))
        if world.tech.unlock_sniper:
            items.append(("sniper",   "Снайпер",     80, 4.0))
        items.append(("toolmaker", "Инструментальщик", 40, 3.0))
        items.append(("supplier",  "Поставщик",  35, 2.5))
        return items

    def handle_click(self, mx_screen, my_screen, world, minimap=None, camera=None):
        if minimap is not None and camera is not None:
            if minimap.handle_click(mx_screen, my_screen, camera):
                return True

        # технологии
        for i, tid in enumerate(world.tech.prices()):
            r = self.tech_button_rect(i)
            if r.collidepoint(mx_screen, my_screen):
                world.tech.buy(tid, world)
                return True

        # постройки
        for i, (pid, label, cost) in enumerate(self.build_buttons):
            r = self.build_button_rect(i)
            if r.collidepoint(mx_screen, my_screen):
                if world.iron_count >= cost:
                    world.placing = pid
                return True

        # мастерские — кнопки заказа патронов
        for w in world.workshops:
            if not w.menu_open:
                continue
            for i, count in enumerate([20, 50, 100]):
                r = self.workshop_button_rect(i)
                if r.collidepoint(mx_screen, my_screen):
                    w.order_ammo(world, count)
                    return True

        # ангары — кнопка производства машины
        for h in world.hangars:
            if not h.menu_open:
                continue
            r = self.hangar_button_rect(0)
            if r.collidepoint(mx_screen, my_screen):
                h.order_truck(world)
                return True

        # казармы — найм
        for bar in world.barracks:
            if not bar.menu_open:
                continue
            items = self._recruits_for(bar, world)
            for i, item in enumerate(items):
                rid, label, cost, t = item
                r = self.recruit_button_rect(i, len(items))
                if r.collidepoint(mx_screen, my_screen):
                    bar.order_produce(world, rid, cost, t)
                    return True

        return False

    def draw(self, screen, world, camera=None, minimap=None):
        self._draw_build_panel(screen, world)
        self._draw_recruit_menus(screen, world)
        self._draw_workshop_menus(screen, world)
        self._draw_hangar_menus(screen, world)
        self._draw_tech_panel(screen, world)
        self._draw_hud(screen, world)
        if minimap is not None and camera is not None:
            minimap.draw(screen, world, camera)

    def _draw_build_panel(self, screen, world):
        title = self.font_big.render("Постройки", True, (220, 220, 240))
        screen.blit(title, (self.bx,
                            self.by - len(self.build_buttons) * (self.bh + 6) - 28))
        for i, (pid, label, cost) in enumerate(self.build_buttons):
            r = self.build_button_rect(i)
            active = (world.placing == pid)
            affordable = world.iron_count >= cost
            bg = (60, 120, 180) if active else ((40, 50, 70) if affordable else (30, 30, 40))
            pygame.draw.rect(screen, bg, r)
            border = (120, 200, 255) if active else (100, 100, 140)
            pygame.draw.rect(screen, border, r, 2)
            color = (230, 230, 230) if affordable else (120, 120, 120)
            screen.blit(self.font.render(label, True, color), (r.x + 10, r.y + 6))
            screen.blit(self.font.render(f"{cost} железа", True, color),
                        (r.x + 10, r.y + 24))

    def _draw_recruit_menus(self, screen, world):
        for bar in world.barracks:
            if not bar.menu_open:
                continue
            items = self._recruits_for(bar, world)
            head = self.font_big.render("Нанять", True, (220, 220, 240))
            first_r = self.recruit_button_rect(0, len(items))
            screen.blit(head, (first_r.x, first_r.y - 28))

            for i, item in enumerate(items):
                rid, label, cost, t = item
                r = self.recruit_button_rect(i, len(items))
                can_queue = (len(bar.queue) < bar.MAX_QUEUE
                             and world.iron_count >= cost
                             and world.can_recruit())
                bg = (40, 50, 70) if can_queue else (30, 30, 40)
                pygame.draw.rect(screen, bg, r)
                pygame.draw.rect(screen, (120, 120, 180), r, 2)
                color = (230, 230, 230) if can_queue else (120, 120, 120)
                screen.blit(self.font.render(f"{label} ({cost})", True, color),
                            (r.x + 6, r.y + 8))

            if bar.queue:
                first = bar.queue[0]
                ratio = 1 - first[3] / first[2]
                pr = pygame.Rect(first_r.x,
                                 first_r.bottom + 6,
                                 int(first_r.width * ratio), 4)
                pygame.draw.rect(screen, (100, 200, 255), pr)
                qtxt = self.font.render(
                    f"В очереди: {len(bar.queue)}/{bar.MAX_QUEUE}",
                    True, (200, 200, 240))
                screen.blit(qtxt, (first_r.x, first_r.bottom + 14))

    def _draw_workshop_menus(self, screen, world):
        for w in world.workshops:
            if not w.menu_open:
                continue
            head = self.font_big.render("Мастерская", True, (220, 220, 240))
            first_r = self.workshop_button_rect(0)
            screen.blit(head, (first_r.x, first_r.y - 28))
            labels = ["20 патронов (40)", "50 патронов (100)", "100 патронов (200)"]
            for i, label in enumerate(labels):
                r = self.workshop_button_rect(i)
                pygame.draw.rect(screen, (40, 50, 70), r)
                pygame.draw.rect(screen, (120, 120, 180), r, 2)
                screen.blit(self.font.render(label, True, (230, 230, 230)),
                            (r.x + 8, r.y + 6))
            # заказ
            if w.order > 0:
                t = self.font.render(f"Заказ: {w.order}", True, (255, 220, 100))
                screen.blit(t, (first_r.x, first_r.bottom + 8))

    def _draw_hangar_menus(self, screen, world):
        for h in world.hangars:
            if not h.menu_open:
                continue
            head = self.font_big.render("Ангар", True, (220, 220, 240))
            r = self.hangar_button_rect(0)
            screen.blit(head, (r.x, r.y - 28))
            pygame.draw.rect(screen, (40, 50, 70), r)
            pygame.draw.rect(screen, (120, 120, 180), r, 2)
            screen.blit(self.font.render(f"Машина ({h.truck_cost})", True, (230, 230, 230)),
                        (r.x + 8, r.y + 6))
            if h.produce_cd > 0:
                ratio = 1 - h.produce_cd / h.produce_time
                pr = pygame.Rect(r.x, r.bottom + 6, int(r.width * ratio), 4)
                pygame.draw.rect(screen, (100, 200, 255), pr)

    def _draw_tech_panel(self, screen, world):
        prices = world.tech.prices()
        title = self.font_big.render("Технологии", True, (220, 220, 240))
        screen.blit(title, (self.screen_w - 260,
                            len(prices) * 38 + 20))
        for i, (tid, (label, cost)) in enumerate(prices.items()):
            r = self.tech_button_rect(i)
            owned = getattr(world.tech, tid)
            affordable = world.iron_count >= cost and not owned
            if owned:
                bg = (40, 100, 40)
            elif affordable:
                bg = (40, 50, 70)
            else:
                bg = (30, 30, 40)
            pygame.draw.rect(screen, bg, r)
            pygame.draw.rect(screen, (120, 120, 180), r, 2)
            color = (230, 230, 230) if (affordable or owned) else (120, 120, 120)
            screen.blit(self.font.render(f"{label} ({cost})", True, color),
                        (r.x + 8, r.y + 6))

    def _draw_hud(self, screen, world):
        screen.blit(self.font_big.render(f"Железо: {world.iron_count}",
                                         True, (200, 220, 255)), (10, 10))
        screen.blit(self.font_big.render(f"Кристаллы: {world.crystal_count}",
                                         True, (150, 230, 255)), (10, 36))
        screen.blit(self.font.render(f"Патроны на складе: {world.supplies.storage}",
                                     True, (240, 220, 100)), (10, 62))
        screen.blit(self.font.render(
            f"Волна: {world.wave_mgr.wave}  (до след. {max(0, world.wave_mgr.timer):.1f}с)",
            True, (255, 180, 180)), (10, 86))
        screen.blit(self.font.render(
            f"HP HQ: {int(world.hq.hp)}/{world.hq.max_hp}",
            True, (180, 200, 255)), (10, 110))
        screen.blit(self.font.render(
            f"Юниты: {world.population()}/{world.pop_limit}",
            True, (200, 255, 200)), (10, 134))