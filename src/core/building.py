from core.utils_types import Pos
from core.tiles import TILES_TYPES
from core.entity import Entity
from core.building_description import *
from core.all_towers import ALL_TOWERS
from core.all_traps import ALL_TRAPS

class Building():
    def __init__(p: Pos, self, c: list[int], b: list[str], n: str):
        self.pos = p
        self.cost = c
        self.building_restriction = b
        self.level = 1
        self.name = n
        self.dead = False

    def get_range_of_effect(self) -> int:
        """
        returns the the area of the building effect, 0 if single target
        
        :return: range of the effect
        :rtype: int
        """
        pass

    def damage(self, e: Entity):
        """
        inflict damage to an entity
        
        :param e: the entity which is recieving the damage
        :type e: Entity
        """
        pass


    def upgrade(self):
        self.level += 1

    def is_upgradable(self) -> bool:
        return self.level < len(self.cost)
    
    def get_construction_cost(self) -> int:
        return self.cost[0]
    
    def get_upgrade_cost(self) -> int:
        if self.is_upgradable:
            return self.cost[self.level]
        else: 
            return 0
        
    def get_short_desc(self) -> str:
        return short_dic[self.name]
    
    def get_long_desc(self) -> str:
        return long_dic[self.name]

