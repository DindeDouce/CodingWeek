export const TILE_SIZE = 36;

// 1. Keep your original keys ("void", "wall"...)
export const ASSETS = {
  "void":    { type: "empty",    src: "./assets/tiles/void.png",     img: null, color: "lightgray" },
  "wall":    { type: "wall",     src: "./assets/tiles/wallD.png",     img: null, color: "#333" },
  "floor":   { type: "floor",    src: "./assets/tiles/floor.png",    img: null, color: "yellow" },
  "treasure":{ type: "treasure", src: "./assets/tiles/wallDUR.png",    img: null, color: "brown" },
  "entrance":{type: "entrance",  src: "./assets/tiles/floor.png",       img: null, color: "brown"},
  "hero":    { type: "hero",     src: "./assets/tiles/hero.png",     img: null, color: "blue" },
  "monster": { type: "monster",  src: "./assets/tiles/monster.png",  img: null, color: "red" },
  "building":{ type: "building", src: "./assets/tiles/building.png", img: null, color: "green" }
};

// Pre-load images logic
for (let key in ASSETS) {
  if (ASSETS[key].src) {
    ASSETS[key].img = new Image();
    ASSETS[key].img.src = ASSETS[key].src;
  }
}