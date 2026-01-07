import { TILE_SIZE, ASSETS } from './config.js';
import { state } from './state.js';

const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

function pixel(x) {
    return x * TILE_SIZE;
}

function draw_asset(asset, gridX, gridY) {
    if (!asset) return;
    const px = pixel(gridX);
    const py = pixel(gridY);

    if (asset.img) {
        ctx.fillStyle = ASSETS[0].color;
        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
        ctx.drawImage(asset.img, px, py, TILE_SIZE, TILE_SIZE);
    } else {
        ctx.fillStyle = asset.color;
        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
        ctx.strokeStyle = "rgba(0,0,0,0.1)";
        ctx.strokeRect(px, py, TILE_SIZE, TILE_SIZE);
    }
}

function draw_entities(list) {
    if (!list) return;
    list.forEach(entity => {
        const asset = ASSETS[entity.type];
        if (asset) draw_asset(asset, entity.x, entity.y);
    });
}

// The main draw function exported to the rest of the app
export function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw Map
    if (state.gridData) {
        for (let y = 0; y < state.gridData.length; y++) {
            for (let x = 0; x < state.gridData[y].length; x++) {
                const tileId = state.gridData[y][x];
                draw_asset(ASSETS[tileId], x, y);
            }
        }
    }

    // Draw Entities
    draw_entities(state.buildings);
    draw_entities(state.treasure);
    draw_entities(state.monsters);
    draw_entities(state.heros);
}