from utils_types import Pos
from tiles import TILES_TYPES
from entity import Entity
from data.building_description import *
import all_traps as trap
import all_towers as tower


ALL_BUILDINGS = [trap.ExplosiveTrap(Pos(-1,-1))]

class Building():
    def __init__(p: Pos, self, c: list[int], b: list[str], n: str):
        self.pos = p
        self.cost = c
        self.building_restriction = b
        self.level = 1
        self.name = n

    def get_range(self) -> int:
        """
        returns the the area of the trap effect, 0 if single target
        
        :return: range of the effect
        :rtype: int
        """
        pass

    def activate(self):
        """
        Notifiy the trap is has been activated, a trap is activated when walked on
        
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

