from game_objects.buildings.blueprint import Blueprint


class ClickMixin:
    def handle_click(self, mx, my, button):
        # режим размещения
        if self.placing:
            if button == 1:
                cost = self.build_costs[self.placing]
                if self.iron_count >= cost:
                    gx, gy = self.snap_to_grid(mx, my)
                    self.iron_count -= cost
                    self.blueprints.append(
                        Blueprint(self.placing, gx, gy, cost))
                    self.placing = None
            elif button == 3:
                self.placing = None
            return

        # казармы
        for b in self.barracks:
            if b.handle_click(self, mx, my, button):
                return
        # мастерские
        for w in self.workshops:
            if w.handle_click(self, mx, my, button):
                return
        # ангары
        for h in self.hangars:
            if h.handle_click(self, mx, my, button):
                return

        # машины — выделение
        for truck in self.trucks:
            if truck.get_rect().collidepoint(mx, my) and button == 1:
                truck.selected = True
                return

        # выделение юнитов
        units = self.all_units()
        if button == 1:
            for u in units:
                u.selected = False
            for u in units:
                if u.handle_click(self, mx, my, button):
                    return
        elif button == 3:
            # если выделена машина — пробуем посадить солдата
            for truck in self.trucks:
                if truck.selected:
                    for u in (self.riflemen + self.antitanks
                              + self.heavies + self.snipers):
                        if u.alive and u.get_rect().collidepoint(mx, my):
                            truck.board_soldier(u)
                            return
            self.order_group(mx, my)

    def order_group(self, mx, my):
        selected = [u for u in self.all_units()
                    if getattr(u, "selected", False)]
        if not selected:
            return
        iron = self.iron_at(mx, my)
        for i, u in enumerate(selected):
            offset_x = (i % 5 - 2) * 22
            offset_y = (i // 5 - 1) * 22
            tx = mx + offset_x
            ty = my + offset_y
            if iron and hasattr(u, "order_gather"):
                u.order_gather(iron)
            else:
                u.order_move(tx, ty)