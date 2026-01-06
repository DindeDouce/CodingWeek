from enum import Enum, auto
from core.utils_types import Pos


class STRATS(Enum):
    BASIC_AI = auto()
    SMART_AI = auto()


class Entity():

    ascii = " "

    def __init__(self, p: Pos, ally: bool, maxhp: int, speed: int, strength: int, home: Pos):
        self.dead = False
        self.position = p
        self.is_ally = ally
        self.maxhp = maxhp
        self.hp = maxhp
        self.speed = speed
        self.strength = strength
        self.clock = speed
        self.has_jewel = False
        self.home = home

    def action(self):
        pass

    def attack(self,other):
        other.hp -= self.strength()
        if other.hp <=0:
            other.mort == True
        if other in [i.carrier for i in treasure.jewels]:
            i.carrier = self

    def __lt__(self, other):
        return self.clock < other.clock

    def __gt__(self, other):
        return self.clock > other.clock
