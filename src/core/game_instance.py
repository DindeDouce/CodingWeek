from enum import Enum, auto
from core.level import Level_template
from core.utils_types import TasMin
<<<<<<< HEAD
=======
from core.building import Building
from core.treasure import Treasure
from core.utils_types import Pos

>>>>>>> origin/main

class GAME_PHASE(Enum):
    BUILDING_PHASE = auto()
    FIGHT_PHASE = auto()


class Game_instance():
    def __init__(self, template: Level_template):
        self.template = template
        self.gold = 0
        self.grid = [[x for x in y] for y in template.grid]
        self.monsters = []
        self.heros = []
        self.towers = []
        self.state = GAME_PHASE.BUILDING_PHASE
        self.score = 0
<<<<<<< HEAD
        self.filemin = TasMin()
    def place(self, trap: building,position:Pos):
        if trap.get_construction_cost() <= self.gold:
=======
        self.Fileaton = TasMin()
        self.treasure = Treasure(template.treasure)
    
    def place(self, building: Building, position: Pos):
        if building.get_construction_cost() <= self.gold:
>>>>>>> origin/main
            placable == True
            if "Tower" in Trap.building_restriction:
                for trap in self.towers:
                    if trap.pos == position:
                        placable = False
                        break
            #Additionnal logic
            if placable:
                towers.append(Trap)
                self.gold -=Trap.cost[0]
                self.score += Trap.cost[0]
    
    def upgrade(self,trap: building):
        if trap.isUpgradable():
            if trap.get_upgrade_cost <= self.gold:
                self.gold -= trap.get_upgrade_cost()
                trap.upgrade()
                self.score += int(Trap.cos[trap.level] * trap.level * 0.75) # Mise à jour du score pour bonifier l'upgrade
    def update(self):
        x = self.tas.pop()
        # /!\ self.action(x) ou équivalent, car il faut que la tour ou le bonhonne joue
        for element in self.tas.tas():
            element.clock -= x.clock
        if x.dead :
            if x in self.monsters:
                self.monsters.remove(x)
            if x in self.heros:
                self.heros.remove(x)
            if x in self.towers:
                slef.towers.remove(x)
        else:
            x.clock = x.speed
            self.tas.add(x)
