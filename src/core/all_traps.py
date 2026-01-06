from traps import Trap
from entity import Entity

class ExplosiveTrap(Trap):
    def __init__(self, p):
        super().__init__(p, c = 100, b = ["BASIC_FLOOR"])
        self.number_of_activation = 2

    def get_range(self) -> int:
        return 3
    
    def activate(self):
        self.number_of_activation -= 1
        if self.number_of_activation == 0:
            #deactivate 
            pass

    def damage(e: Entity):
        e.hp -= 20
