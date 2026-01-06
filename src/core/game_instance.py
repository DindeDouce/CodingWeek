from enum import Enum, auto
from core.level import Level_template
from core.utils_types import TasMin
from core.buildings.building import Building
from core.treasure import Treasure
from core.utils_types import Pos
from core.buildings.all_buildings import ALL_BUILDINGS
from core.entity import Entity

class GAME_PHASE(Enum):
    BUILDING_PHASE = auto()
    FIGHT_PHASE = auto()


class Game_instance():
    def __init__(self, template: Level_template):
        self.template = template
        self.gold = 0
        self.grid = [[x for x in y] for y in template.grid]
        self.monsters: list[Entity] = []
        self.heros: list[Entity] = []
        self.buildings: list[Building] = []
        self.state = GAME_PHASE.BUILDING_PHASE
        self.score = 0
        self.fileaction = TasMin()
        self.treasure = Treasure(template.treasure)
    
    def can_place(self, building: Building, pos: Pos) -> bool:
        placable = True
        if building.get_construction_cost() > self.gold:
            placable = False
            
        if "building" in building.building_restriction:
            for nbuilding in self.buildings:
                if nbuilding.pos == pos:
                    placable = False
                    break

        tile = self.grid[pos.x][pos.y]
        if tile.type in building.building_restriction:
            placable = False

        return placable

    def place(self, building: Building, pos: Pos):
            if self.can_place(building, pos):
                self.buildings.append(building)
                self.gold -= building.get_construction_cost()
                self.score += building.get_construction_cost()


    def upgrade(self, building: Building):
        if building.isUpgradable():
            if building.get_upgrade_cost <= self.gold:
                self.gold -= building.get_upgrade_cost()
                building.upgrade()
                self.score += int(building.cos[building.level] * building.level * 0.75) # Mise à jour du score pour bonifier l'upgrade

    
    def get_tile_info(self, pos: Pos) -> dict:

        info = {}

        for monsters in self.monsters:
            if monsters.pos == pos:
                info["monster"] = monsters


        for buildings in self.buildings:
            if buildings.pos == pos:
                info["building"] = buildings


        for hero in self.heros:
            if hero.pos == pos:
                info["hero"] = hero

        info["tile"] = self.grid[pos.x][pos.y]

        return info

    def get_placeable_buildings(self, pos: Pos) -> list[str]:
        res = list()

        for building in ALL_BUILDINGS:
            if self.can_place(building, pos):
                res.append(building.name)
        
        return res

    def move_entity(self, ent: Entity, p: Pos):
        if self.grid[p.x][p.y].walkable:
            for m in self.monsters:
                if m.position == p:
                    # TODO: ATTACK
                    return

            for h in self.heros:
                if h.position == p:
                    # TODO: ATTACK
                    return
            ent.position = p

    def update_entity(self, ent: Entity):
        blocked = []
        blocked += [x.position for x in self.buildings]
        if ent.is_ally:
            pass
        if ent.has_jewel:
            pass

    
    def update(self):
        x = self.Fileaton.pop()
        # /!\ self.action(x) ou équivalent, car il faut que la tour ou le bonhonne joue
        for element in self.tas.tas():
            element.clock -= x.clock
        if x.dead :
            if x in self.monsters:
                self.monsters.remove(x)
            if x in self.heros:
                self.heros.remove(x)
            if x in self.towers:
                self.towers.remove(x)
        else:
            x.clock = x.speed
            self.Fileaton.add(x)
    
    def get_placeable_buildings(self, pos: Pos) -> list[Building]:

        res = list()

        for building in ALL_BUILDINGS:
            if self.can_place(building, pos):
                res.append(building)
        
        return res