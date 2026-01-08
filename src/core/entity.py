from enum import Enum, auto
from .utils_types import Pos


class STRATS(Enum):
    BASIC_AI = auto()
    SMART_AI = auto()


class Entity():

    ascii = " "

    def __init__(self, p: Pos, ally: bool, maxhp: int, speed: int, strength: int, name: str):
        self.name = name
        self.dead = False
        self.position = p
        self.is_ally = ally
        self.maxhp = maxhp
        self.hp = maxhp
        self.speed = speed
        self.strength = strength
        self.clock = speed
        self.has_jewel = False
        self.home = p

    def action(self):
        pass

    def attack(self, other):
        other.take_damage(self.strength)

    def take_damage(self,n:int):
        self.hp -= n
        if self.hp <= 0:
            self.dead = True
    def get_hp(self):
        return self.hp
    
    def get_max_hp(self):
        return self.maxhp

    def get_speed(self) -> int:
        return self.speed
    
    def __lt__(self, other):
        return self.clock < other.clock

    def __gt__(self, other):
        return self.clock > other.clock
