from core.buildings.building import Building
from core.buildings.all_towers import *
from core.buildings.all_traps import *
from core.buildings.tower import Tower
from core.buildings.trap import Trap
from core.buildings.tiles import *
from core.utils_types import Pos
from core.all_entities import *
from core.entity import Entity
from core.level import import_map_from_index
from core.utils_types import Pos
from core.splash_text import get_random_splash_text
from core.consts import MAPS_PATH, X_MAX, Y_MAX
from core.game_instance import *
from core.tiles import TILES_TYPES
from core.treasure import Jewel

from core.utils_types import Pos

def dict_to_building(dict: dict[str][int|bool|str]) -> Building:
    building_pos = Pos(dict["position"][0], dict["position"][1])

    if dict["name"] == "Archer Tower" :
        new_tower = ArcherTower(building_pos)
        new_tower.hp = dict["hp"]
    
    elif dict["name"] == "Explosive Trap":
        new_tower = ExplosiveTrap(building_pos)
        new_tower.number_of_activation = dict["activation"]

    else:
        raise Exception("Batiment non existant. \n Il n'a peut-être pas été ajouté à web/recreator.py :3")

    new_tower.level = dict["level"]
    new_tower.dead = dict["dead"]

    return new_tower

def dict_to_entity(dict: dict[str][int|bool|str]) -> Entity:
    if dict["name"] == "Rat":
        new_entity = Rat()

    if dict["name"] == "Paladin":
        new_entity = Paladin()

    else:
        raise Exception("Entitée non existante. \n Il n'a peut-être pas été ajouté à web/recreator.py >:3")
    
    new_entity.dead = dict["dead"]
    new_entity.position = Pos(dict["position"][0], dict["position"][1])
    new_entity.is_ally = dict["ally"]
    new_entity.maxhp = dict["maxhp"]
    new_entity.hp = dict["hp"]
    new_entity.strength = dict["strength"]
    new_entity.has_jewel = dict["has_jewel"]
    new_entity.home = dict["home"]

    return new_entity

def dict_to_jewel(dict: dict[str][int], entity_list: list[Entity]) -> Jewel:
    jewel_pose = Pos(dict["position"][0], dict["position"][1])
    new_jewel = Jewel(jewel_pose)
    for entity in entity_list:
        if entity.position == jewel_pose:
            new_jewel.carried = True
            new_jewel.carrier = entity
    return new_jewel

def num_to_tile(num):
    lookup = {
        0: 0, # VOID
        1: 3, # WALL
        2: 2, # FLOOR
        3: 1, # BUILDING
        4: 1, # BUILDING
        5: 4, # TREASURE
        6: 5  # ENTRANCE
    }
    tile_index = lookup.get(num, 0)
    return ALL_TILES[tile_index]
def index_to_grid(ind):
    return [[num_to_tile(i) for i in j]for j in ind]