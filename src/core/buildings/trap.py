from core.buildings.building import Building

class Trap(Building):
    def __init__(self, p, c, b, n, noa: int):
        super().__init__(self, c, b, n)
        self.number_of_activation = noa


    def activate(self):
        """
        Notifiy the trap is has been activated, a trap is activated when walked on
        
        """
        pass

    def activate(self):
        self.number_of_activation -= 1
        if self.number_of_activation == 0:
            self.dead = True