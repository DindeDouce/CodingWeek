from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.encoders import jsonable_encoder

import json
import os


# ... existing imports ...

def test_object():
    level = import_map_from_index(MAPS_PATH, 1)
    comp = Game_instance(level)
    
    print(to_dict(comp))


