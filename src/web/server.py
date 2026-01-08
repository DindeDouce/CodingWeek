from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.encoders import jsonable_encoder
from ..core.level import import_map_from_index
from ..core.consts import MAPS_PATH, X_MAX, Y_MAX
from ..core.game_instance import Game_instance
from .to_dict import to_dict
import json
import os



def test_object():
    level = import_map_from_index(MAPS_PATH, 1)
    comp = Game_instance(level)
    
    import json

def test_object():
    level = import_map_from_index(MAPS_PATH, 1)
    comp = Game_instance(level)
    
    data_dict = to_dict(comp)

    json_str = json.dumps(data_dict, indent=4, default=str)
    
    print(json_str)


