import random
from settings import MWidth, MHeight
from game_objects.bugs.mini import Mini


class WaveManager:
    def __init__(self):
        self.wave = 0
        self.timer = 5.0          # пауза до первой волны
        self.between = 8.0        # пауза между волнами
        self.active = False
        self.to_spawn = 0
        self.spawned = 0
        self.spawn_timer = 0
        self.hp_mult = 1.0
        self.dmg_mult = 1.0

    def update(self, dt, bugs):
        if not self.active:
            self.timer -= dt
            if self.timer <= 0:
                self._start_wave()
            return

        # спавним по одному
        if self.spawned < self.to_spawn:
            self.spawn_timer -= dt
            if self.spawn_timer <= 0:
                bugs.append(self._make_bug())
                self.spawned += 1
                self.spawn_timer = 0.4
            return

        # волна кончилась, когда все жуки мертвы
        if not bugs:
            self.active = False
            self.timer = self.between

    def _start_wave(self):
        self.wave += 1
        self.active = True
        self.to_spawn = 3 + self.wave * 2
        self.spawned = 0
        self.spawn_timer = 0
        self.hp_mult = 1.0 + (self.wave - 1) * 0.25
        self.dmg_mult = 1.0 + (self.wave - 1) * 0.15

    def _make_bug(self):
        side = random.randint(0, 3)
        if side == 0:
            x, y = random.randint(0, MWidth), 0
        elif side == 1:
            x, y = random.randint(0, MWidth), MHeight
        elif side == 2:
            x, y = 0, random.randint(0, MHeight)
        else:
            x, y = MWidth, random.randint(0, MHeight)
        return Mini(x, y)