from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.encoders import jsonable_encoder
from core.level import import_map_from_index
from core.utils_types import Pos
from core.splash_text import get_random_splash_text
from core.consts import MAPS_PATH, X_MAX, Y_MAX
from core.game_instance import *
from core.tiles import TILES_TYPES
import json
import os
from core.buildings.building import Building
from core.buildings.all_towers import *
from core.buildings.all_traps import *
from core.buildings.tower import Tower
from core.buildings.trap import Trap


# ... existing imports ...

def test_object():
    level = import_map_from_index(MAPS_PATH, 1)
    comp = Game_instance(level)
    
    print(to_dict(comp))

def to_dict(game :Game_instance):
        gold = game.gold
        score = game.score
        if game.state == GAME_PHASE.BUILDING_PHASE:
          phase = 0
        else :
          phase = 1
        monsters = [entity_to_dict(m) for m in game.monsters]
        heros = [entity_to_dict(h) for h in game.heros]
        building = [building_to_dict(b) for b in game.buildings]
        treasure = [jewel_to_dict(j) for j in game.treasure.jewels]
        grid = [[tiles_types_to_num(x.type) for x in y] for y in game.grid]
        heros_left_to_spawn =[(entity_to_dict(x),y) for (x,y) in game.heros_left_to_spawn]
        return {
            "gold": gold,
            "score": score,
            "state": phase,
            "monsters": monsters,
            "heros": heros,
            "buildings": building,
            "treasure": treasure,
            "grid": grid,
            "time_until_next_wave" : game.time_until_next_wave,
            "wave_clock": game.wave_clock,
            "heros_left_to_spawn":heros_left_to_spawn,
            "finished": game.finished,
            "won": game.won         
        }
def entity_to_dict(entity):
  return {
    "dead" : entity.dead,
    "position" : (entity.position.x,entity.position.y),
    "ally" : entity.is_ally,
    "maxhp" : entity.maxhp,
    "hp":entity.hp,
    "strength" : entity.strength,
    "has_jewel" : entity.has_jewel,
    "home": entity.home
  }

def building_to_dict(building):
  if isinstance(building,Tower):
    return {
    "name" : building.name,
    "position" : (building.pos.x, building.pos.y),
    "level" : building.level,
    "dead" : building.dead,
    "hp" : building.hp,
    }
  else:
    return {
    "name" : building.name,
    "position" : (building.pos.x, building.pos.y),
    "level" : building.level,
    "dead" : building.dead,
    "activation" : building.number_of_activation
    }
  


def jewel_to_dict(jewel):
  return {
    "position" : (jewel.pos.x,jewel.pos.y)
  }

def tiles_types_to_num(tile):
  if tile == TILES_TYPES.VOID:
    return 0
  if tile == TILES_TYPES.BASIC_WALL:
    return 1
  if tile == TILES_TYPES.BASIC_FLOOR:
    return 2
  if tile == TILES_TYPES.BASIC_BUILDING:
    return 3
  if tile == TILES_TYPES.BASIC_BUILDING:
    return 4
  if tile == TILES_TYPES.TREASURE:
    return 5
  if tile == TILES_TYPES.ENTRANCE:
    return 6
  
