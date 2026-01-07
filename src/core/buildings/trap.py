from core.buildings.building import Building
from cli.cli_logging import log_message


class Trap(Building):
    def __init__(self, p, c, b, n, noa: int):
        speed = 1
        clock = speed
        super().__init__(p, c, b, n, speed, clock)
        self.number_of_activation = noa

    def activate(self):
        self.number_of_activation -= 1
        log_message(f"il reste {self.number_of_activation} utilisations de la bombe ")
        if self.number_of_activation == 0:
            self.dead = True

    def __lt__(self, other):
        return self.clock < other.clock

    def __gt__(self, other):
        return self.clock > other.clock