from core.buildings.building import Building

class Trap(Building):
    def __init__(self, p, c, b, n, noa: int):
        super().__init__(p, c, b, n)
        self.number_of_activation = noa

    def activate(self):
        self.number_of_activation -= 1
        if self.number_of_activation == 0:
            self.dead = True