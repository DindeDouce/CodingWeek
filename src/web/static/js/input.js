import { TILE_SIZE } from './config.js';
import { getPlaceableBuildings } from './network.js';
export function initInput() {
    console.log("Input system initialized.");

    document.addEventListener("click", (event) => {
        const canvas = document.querySelector("canvas");

        if (!canvas || event.target !== canvas) return;

        const rect = canvas.getBoundingClientRect();
        const mouseX = event.clientX - rect.left;
        const mouseY = event.clientY - rect.top;

        const gridX = Math.floor(mouseX / TILE_SIZE);
        const gridY = Math.floor(mouseY / TILE_SIZE);

        console.log(`Clicked Tile: [ Y: ${gridX}, X: ${gridY} ]`);
        const buildings = getPlaceableBuildings(gridY, gridX).then(options => {
            if (options.length > 0) {
                alert("You can build: " + options.join(", "));
            }
        });
    });
}