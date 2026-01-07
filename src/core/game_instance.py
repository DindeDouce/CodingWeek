from enum import Enum, auto
from core.level import Level_template
from core.utils_types import TasMin
from core.buildings.building import Building
from core.treasure import Treasure
from core.utils_types import Pos
from core.buildings.all_buildings import ALL_BUILDINGS
from core.entity import Entity
from core.tiles import TILES_TYPES
from core.pathfinding import Astar


class GAME_PHASE(Enum):
    BUILDING_PHASE = auto()
    FIGHT_PHASE = auto()


class Game_instance():
    def __init__(self, template: Level_template):
        self.template = template
        self.gold = 100000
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

        if "building" in building.building_restriction:
            for nbuilding in self.buildings:
                if nbuilding.pos == pos:
                    placable = False
                    break

        tile = self.grid[pos.x][pos.y]
        if tile.type in building.building_restriction:
            placable = False

        if tile.type == TILES_TYPES.TREASURE or tile.type == TILES_TYPES.ENTRANCE:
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
                # Mise à jour du score pour bonifier l'upgrade
                self.score += int(building.cos[building.level]
                                  * building.level * 0.75)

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
                res.append(building)

        return res

    def move_entity(self, ent: Entity, p: Pos):
        if self.grid[p.x][p.y].walkable:
            for m in self.monsters:
                if m.position == p:
                    ent.attack(m)
                    return

            for h in self.heros:
                if h.position == p:
                    ent.attack(h)
                    return
            ent.position = p

    def update_entity(self, ent: Entity):
        blocked = []
        blocked += [x.pos for x in self.buildings]
        if ent.is_ally:
            blocked += [x.position for x in self.monsters]
        else:
            blocked += [x.position for x in self.heros]
        p = None
        if ent.is_ally:
            min_p = ent.position
            min_d = 9999
            for j in self.heros:
                if min_d < ent.position.dist(j.pos):
                    min_p = j.pos
                    min_d = ent.position.dist(j.pos)
            p = Astar(self.grid, ent.position, min_p, blocked=blocked)
        else:
            if ent.has_jewel:
                p = Astar(self.grid, ent.position, ent.home, blocked=blocked)
            else:
                min_p = self.treasure.pos
                min_d = 9999
                for j in self.treasure.jewels:
                    if j.present:
                        if min_d < ent.position.dist(j.pos):
                            min_p = j.pos
                            min_d = ent.position.dist(j.pos)

                p = Astar(self.grid, ent.position,
                          min_p, blocked=blocked)
            if p is None:
                return
        if len(p) <= 1:
            return None
        self.move_entity(ent, p[1])

        for j in self.treasure.jewels:
            if not j.carried:
                if j.pos == ent.position:
                    j.take(ent)

    def update_build(self, building: Building):
        building.attack(self.heros)

    def update(self):
        x = self.Fileaton.pop()
        if isinstance(x, Entity):
            self.update_entity(x)
        if isinstance(x, Building):
            self.update_build(x)
        for element in self.tas.tas():
            element.clock -= x.clock
        if x.dead:
            if x in self.monsters:
                self.monsters.remove(x)
            if x in self.heros:
                if x.has_jewel:
                    for j in self.treasure.jewels:
                        if j.carrier == x:
                            j.drop()
                            break
                self.heros.remove(x)
            if x in self.towers:
                self.towers.remove(x)
        else:
            x.clock = x.speed
            self.Fileaton.add(x)
