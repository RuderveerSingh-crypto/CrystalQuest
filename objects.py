"""Abstract game objects and their concrete behaviours."""
from abc import ABC, abstractmethod
import math
from settings import WIDTH, MAX_HEALTH

class GameObject(ABC):
    def __init__(self, x, y, radius):
        self.x, self.y, self.radius = x, y, radius

    def touches(self, player):
        return math.hypot(self.x-player.x, self.y-player.y) <= self.radius+player.radius

    @abstractmethod
    def update(self, player, dt, level):
        pass

    @abstractmethod
    def interact(self, player):
        """Return True if this object should be removed."""
        pass

    @abstractmethod
    def draw(self, canvas):
        pass

    def circle(self, canvas, color, outline=''):
        r = self.radius
        canvas.create_oval(self.x-r, self.y-r, self.x+r, self.y+r, fill=color, outline=outline, width=2)

class Crystal(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 12)
        self.phase = 0

    def update(self, player, dt, level):
        self.phase = (self.phase + dt*4) % (2*math.pi)

    def interact(self, player):
        player.add_score(10)
        return True

    def draw(self, canvas):
        x,y,r = self.x,self.y,self.radius
        canvas.create_polygon(x,y-r,x+r,y,x,y+r,x-r,y,fill='#56e8d2',outline='#d0fff4',width=2)
        glow = 2 + 2*math.sin(self.phase)
        canvas.create_oval(x-glow,y-glow,x+glow,y+glow,fill='white',outline='')

class HealthPack(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 13)

    def update(self, player, dt, level):
        pass  # Health packs stay in place.

    def interact(self, player):
        if player.health < MAX_HEALTH:
            player.heal()
            return True
        return False

    def draw(self, canvas):
        self.circle(canvas, '#287c61', '#91ffd0')
        x,y=self.x,self.y
        canvas.create_line(x-7,y,x+7,y,fill='white',width=4)
        canvas.create_line(x,y-7,x,y+7,fill='white',width=4)

class Enemy(GameObject):
    def __init__(self, x, y, speed):
        super().__init__(x,y,16)
        self.speed = speed

    def interact(self, player):
        player.damage()
        return False

class Chaser(Enemy):
    def update(self, player, dt, level):
        dx,dy=player.x-self.x,player.y-self.y
        distance=math.hypot(dx,dy)
        if distance:
            step=min(distance,(self.speed+level*9)*dt)
            self.x += dx/distance*step
            self.y += dy/distance*step

    def draw(self, canvas):
        self.circle(canvas, '#ec5375', '#ffb7b7')
        canvas.create_line(self.x-6,self.y-4,self.x+6,self.y-4,fill='#331322',width=3)

class Patroller(Enemy):
    def __init__(self,x,y,speed):
        super().__init__(x,y,speed)
        self.direction=1

    def update(self, player, dt, level):
        self.x += self.direction*(self.speed+level*12)*dt
        if self.x >= WIDTH-self.radius:
            self.x=WIDTH-self.radius
            self.direction=-1
        elif self.x <= self.radius:
            self.x=self.radius
            self.direction=1

    def draw(self, canvas):
        self.circle(canvas, '#f6ad48', '#ffe5a8')
        canvas.create_line(self.x-7,self.y,self.x+7,self.y,fill='#442700',width=3)
