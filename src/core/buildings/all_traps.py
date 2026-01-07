from core.buildings.trap import Trap
from core.entity import Entity
from core.tiles import TILES_TYPES
from cli.cli_logging import log_message


class ExplosiveTrap(Trap):
    """
    A trap with huge AOE damages but few utilisations
    """
    def __init__(self, p):
        cost = [100, 1000, 2500]
        building_restriction = [TILES_TYPES.BASIC_WALL, TILES_TYPES.VOID]
        name = "Explosive Trap"
        number_of_activation = 2
        super().__init__(p, cost, building_restriction, name, number_of_activation)

    def get_range_of_effect(self) -> int:
        return 3 + self.level

    def damage(self, e: Entity):
        e.hp -= 20 * self.level
        log_message(f"L'entité a {e.hp}")
        super().damage(e)

    def place_to(self, p) -> Trap:
        cloned = ExplosiveTrap(p)
        return cloned
    
    def attack(self, enemies):
        in_range = []
        center = self.pos
        explose_flag = False

        for enemy in enemies:
            if enemy.position.dist(center) <= self.get_range_of_effect():
                in_range.append(enemy)

                if enemy.position == self.pos:
                    explose_flag = True

        if explose_flag:
            for enemy in in_range:
                self.damage(enemy)
                self.activate()


