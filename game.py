"""Game rules, separate from the graphical interface."""
import math
import random

from settings import WIDTH, HEIGHT, TARGET, MAX_HEALTH
from player import Player
from objects import Crystal, HealthPack, Chaser, Patroller


class Game:
    """Manage gameplay, difficulty, object spawning and game states."""

    def __init__(self, seed=None):
        self.random = random.Random(seed)
        self.state = 'menu'
        self.reset()

    @property
    def level(self):
        return min(4, 1 + self.player.score // 30)

    def reset(self):
        self.player = Player()
        self.objects = [Chaser(70, 70, 72), Patroller(100, 155, 105),
                        Patroller(700, 400, 95)]
        self.last_level = 1
        for _ in range(3):
            self.spawn(Crystal)
        self.spawn(HealthPack)

    def spawn(self, kind):
        """Place a collectible away from the player and other objects."""
        for _ in range(100):
            x = self.random.randint(35, WIDTH - 35)
            y = self.random.randint(35, HEIGHT - 35)
            away_from_player = math.hypot(x - self.player.x,
                                          y - self.player.y) > 110
            away_from_objects = all(math.hypot(x - obj.x, y - obj.y) > 40
                                    for obj in self.objects)
            if away_from_player and away_from_objects:
                self.objects.append(kind(x, y))
                return

    def spawn_chaser(self):
        """Spawn a new enemy in the corner farthest from the player."""
        corners = [(25, 25), (WIDTH - 25, 25), (25, HEIGHT - 25),
                   (WIDTH - 25, HEIGHT - 25)]
        x, y = max(corners, key=lambda pos: math.hypot(
            pos[0] - self.player.x, pos[1] - self.player.y))
        self.objects.append(Chaser(x, y, 65))

    def start(self):
        self.reset()
        self.state = 'playing'

    def toggle_pause(self):
        if self.state == 'playing':
            self.state = 'paused'
        elif self.state == 'paused':
            self.state = 'playing'

    def update(self, keys, dt):
        if self.state != 'playing':
            return
        self.player.update(keys, dt)
        # Dynamic dispatch: all objects share the same interface.
        for obj in self.objects[:]:
            obj.update(self.player, dt, self.level)
            if obj.touches(self.player) and obj.interact(self.player):
                self.objects.remove(obj)
        if self.player.health == 0:
            self.state = 'lost'
            return
        if self.player.score >= TARGET:
            self.state = 'won'
            return
        while self.level > self.last_level:
            self.spawn_chaser()
            self.last_level += 1
        crystal_count = sum(isinstance(obj, Crystal) for obj in self.objects)
        for _ in range(3 - crystal_count):
            self.spawn(Crystal)
        has_pack = any(isinstance(obj, HealthPack) for obj in self.objects)
        if self.player.health < MAX_HEALTH and not has_pack:
            self.spawn(HealthPack)
