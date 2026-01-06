from utils_types import Pos
from tiles import TILES_TYPES
from entity import Entity

class Trap():
    def __init__(self, p:Pos, c: int, b: list[str]):
        self.pos = p
        self.cost = c
        self.building_restriction = b
        self.level = 1
        self.number_of_activation = 1

    def get_range() -> int:
        """
        returns the the area of the trap effect, 0 if single target
        
        :return: range of the effect
        :rtype: int
        """
        pass

    def activate():
        """
        Notifiy the trap is has been activated, a trap is activated when walked on
        
        """
        pass

    def damage(e: Entity):
        """
        inflict damage to an entity
        
        :param e: the entity which is recieving the damage
        :type e: Entity
        """
        pass


    def set_level(self, i: int):
        self.level += i

