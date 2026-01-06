from core.building import Building
from entity import Entity

class ExplosiveTrap(Building):
    """
    A trap with huge AOE damages but few utilisations
    """
    def __init__(self, p):
        super().__init__(p, c = [100, 1000, 2500], b = ["BASIC_FLOOR"], n = "Explosive Trap")
        self.number_of_activation = 2

    def get_range(self) -> int:
        return 3 + self.level
    
    def activate(self):
        self.number_of_activation -= 1
        if self.number_of_activation == 0:
            #deactivate 
            pass

    def damage(self, e: Entity):
        e.hp -= 20 * self.level
