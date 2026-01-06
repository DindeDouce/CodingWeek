from enum import Enum, auto
from core.level import Level_template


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
    
    def place(self, trap: building,position:Pos):
        if Trap.cost[0] <= self.gold:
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
            if trap.cost[trap.level] <= self.gold:
                self.gold -= Trap.cost[trap.level]
                trap.upgrade()
                self.score += int(Trap.cos[trap.level] * trap.level * 0.75) # Mise à jour du score pour bonifier l'upgrade

    
    def get_tile_info(self, pos) -> dict:

        info = {}

        for monsters in self.monsters:
            if monsters.pos == pos:
                info["monster"] = monsters
        
        for tower in self.towers:
            if tower.pos == pos:
                info["tower"] = tower
        
        for hero in self.heros:
            if hero.pos == pos:
                info["hero"] = hero

        info["tile"] = self.grid[pos.x][pos.y]

        return info