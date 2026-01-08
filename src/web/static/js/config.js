export const TILE_SIZE = 36;

export const ASSETS = {
  "void": { type: "empty", color: "lightgray" },
  "wall": { type: "wall", color: "#333" },
  "floor": { type: "floor", color: "yellow" },
  "treasure": { type: "treasure", color: "brown" },
  "hero":    { type: "hero", color: "blue" },
  "monster": { type: "monster", color: "red" },
  "building":{ type: "building", color: "green" }
};

// Pre-load images logic
for (let key in ASSETS) {
  if (ASSETS[key].src) {
    ASSETS[key].img = new Image();
    ASSETS[key].img.src = ASSETS[key].src;
  }
}