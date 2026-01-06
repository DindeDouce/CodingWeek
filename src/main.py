from core.utils_types import TasMin
from core.level import import_map


t = import_map("assets/map1.map")
print(t.treasure.x, t.treasure.y)
