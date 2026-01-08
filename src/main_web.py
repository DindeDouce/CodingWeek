from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .web.to_dict import to_dict
from .core.level import import_map, import_map_from_index
from .core.game_instance import Game_instance

app = FastAPI()


@app.get("/game-update/{num_gens}")
def get_update(num_gens: int):
    return to_dict(Game_instance(import_map("data/maps/map1.map")))


@app.get("/get-startup-game/{id}")
def get_start_game(id: int):
    return to_dict(Game_instance(import_map_from_index("data/maps", id)))


@app.get("/get-map-info/{id}")
def get_map_info(id: int):
    d = to_dict(Game_instance(import_map_from_index("data/maps", id)))
    print(d["waves"])
    return {"grid": d["grid"], "nb_waves": len(d["waves"])}


app.mount("/", StaticFiles(directory="src/web/static", html=True), name="static")
