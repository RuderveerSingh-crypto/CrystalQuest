"""Player movement and encapsulated game statistics."""
import math
from settings import WIDTH, HEIGHT, PLAYER_SPEED, MAX_HEALTH

class Player:
    radius = 15

    def __init__(self):
        self.x, self.y = WIDTH / 2, HEIGHT / 2
        self.__health = MAX_HEALTH
        self.__score = 0
        self.__cooldown = 0

    @property
    def health(self):
        return self.__health

    @property
    def score(self):
        return self.__score

    @property
    def protected(self):
        return self.__cooldown > 0

    def add_score(self, points):
        if not isinstance(points, int) or isinstance(points, bool) or points < 0:
            raise ValueError('Points must be a non-negative integer')
        self.__score += points

    def heal(self):
        self.__health = min(MAX_HEALTH, self.__health + 1)

    def damage(self):
        if not self.protected and self.health > 0:
            self.__health -= 1
            self.__cooldown = 1.5

    def update(self, keys, dt):
        dx = int(bool(keys & {'d', 'right'})) - int(bool(keys & {'a', 'left'}))
        dy = int(bool(keys & {'s', 'down'})) - int(bool(keys & {'w', 'up'}))
        length = math.hypot(dx, dy)
        if length:
            self.x += dx / length * PLAYER_SPEED * dt
            self.y += dy / length * PLAYER_SPEED * dt
        self.x = max(self.radius, min(WIDTH-self.radius, self.x))
        self.y = max(self.radius, min(HEIGHT-self.radius, self.y))
        self.__cooldown = max(0, self.__cooldown - dt)
