from core.buildings.building import Building
from core.buildings.all_towers import *
from core.buildings.all_traps import *
from core.buildings.tower import Tower
from core.buildings.trap import Trap
from core.utils_types import Pos

def dict_to_building(dict: dict[str][int|bool|str]) -> Building:
    building_pos = Pos(dict["pos"][0], dict["pos"][1])

    if dict["name"] == "Archer Tower" :
        new_tower = ArcherTower(building_pos)
        new_tower.hp = dict["hp"]
    
    elif dict["name"] == "Explosive Trap":
        new_tower = ExplosiveTrap(building_pos)
        new_tower.number_of_activation = dict["activation"]

    else:
        raise Exception("Batiment non existant. \n Il n'a peut-être pas été ajouté à web/building_creator.py :3")

    new_tower.level = dict["level"]
    new_tower.dead = dict["dead"]

    return new_tower