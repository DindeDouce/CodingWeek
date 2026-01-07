from core.buildings.tower import Tower
from core.entity import Entity
from core.tiles import TILES_TYPES
from core.tiles import TILES_TYPES

class ArcherTower(Tower):
    def __init__(self, p):
        cost = [100, 100, 200, 300, 500]
        building_restriction = [TILES_TYPES.BASIC_WALL, TILES_TYPES.BASIC_FLOOR, TILES_TYPES.VOID]
        name = "Archer Tower"
        speed = "5"
        clock = speed
        base_range = 4
        hp = 300
        super().__init__(p, cost, building_restriction, name, speed, clock, base_range, hp)

    def get_range(self) -> int:
        return self.base_range + self.level - 1
    
    def get_range_of_effect(self) -> int:
        return 0
    
    def damage(self, e: Entity):
        e.hp -= 5 + self.level

    def get_hp(self) -> int:
        return self.hp + self.level * 100
    
    def place_to(self, p) -> Tower:
        cloned = ArcherTower(p)
        return cloned
    
    

    