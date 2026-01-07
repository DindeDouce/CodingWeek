export const TILE_SIZE = 36;

export const ASSETS = {
  0: { type: "empty", color: "lightgray" },
  1: { type: "wall", color: "#333" },
  2: { type: "floor", color: "yellow" },
  3: { type: "treasure", color: "brown" },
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