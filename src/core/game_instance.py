from enum import Enum, auto
from core.level import Level_template
from core.utils_types import TasMin
from core.building import Building
from core.tresor import Tresor
from core.utils_types import Pos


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
        self.buildings = []
        self.state = GAME_PHASE.BUILDING_PHASE
        self.score = 0
        self.Fileaton = TasMin()
        self.tresor = Tresor(template.tresor)
    
    def place(self, building: Building, position: Pos):
        if building.get_construction_cost() <= self.gold:
            placable == True
            if "building" in building.building_restriction:
                for nbuilding in self.buildings:
                    if nbuilding.pos == position:
                        placable = False
                        break
            #Additionnal logic
            if placable:
                self.buildings.append(building)
                self.gold -= building.get_construction_cost()
                self.score += building.get_construction_cost()
    
    def upgrade(self, building: Building):
        if building.isUpgradable():
            if building.get_upgrade_cost <= self.gold:
                self.gold -= building.get_upgrade_cost()
                building.upgrade()
                self.score += int(building.cos[building.level] * building.level * 0.75) # Mise à jour du score pour bonifier l'upgrade

    
    def get_tile_info(self, pos) -> dict:

        info = {}

        for monsters in self.monsters:
            if monsters.pos == pos:
                info["monster"] = monsters
        
        for buildings in self.buildings:
            if buildings.pos == pos:
                info["tower"] = buildings
        
        for hero in self.heros:
            if hero.pos == pos:
                info["hero"] = hero

        info["tile"] = self.grid[pos.x][pos.y]

        return info
    
        
    def get_placeable_buildings(self, pos) -> list[str]:
        tile = self.grid[pos.x][pos.y]
        placeable_buildings = []

        for building_name, building_template in self.template.buildings.items():
            if tile_type in building_template.building_restriction:
                placeable_buildings.append(building_name)
        
        return placeable_buildings