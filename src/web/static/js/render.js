import { TILE_SIZE, ASSETS } from './config.js';
import { state } from './state.js';

// 1. Change from 'const' to 'let' so we can assign them later
let canvas;
let ctx;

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

// 2. Helper function to create or resize the canvas
function setupCanvas() {
    // If no grid exists yet, we can't calculate size
    if (!state.grid || state.grid.length === 0) return;

    const gridHeight = state.grid.length;
    const gridWidth = state.grid[0].length;
    
    // Calculate required pixel size
    const requiredWidth = gridWidth * TILE_SIZE;
    const requiredHeight = gridHeight * TILE_SIZE;

    // Create canvas if it doesn't exist
    if (!canvas) {
        canvas = document.createElement("canvas");
        document.body.appendChild(canvas); // Inject into HTML
        ctx = canvas.getContext("2d");
        console.log("Canvas created dynamically");
    }

    // Resize only if dimensions changed (prevents flickering)
    if (canvas.width !== requiredWidth || canvas.height !== requiredHeight) {
        canvas.width = requiredWidth;
        canvas.height = requiredHeight;
        console.log(`Canvas resized to: ${requiredWidth}x${requiredHeight}`);
    }
}

// The main draw function exported to the rest of the app
export function draw() {
    // 3. Setup/Resize canvas before drawing
    setupCanvas();

    // Safety check: if canvas failed to create (e.g. no grid yet), stop
    if (!ctx) return; 

    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // console.log("Started drawing");

    // Draw Map
    if (state.grid) {
        for (let y = 0; y < state.grid.length; y++) {
            for (let x = 0; x < state.grid[y].length; x++) {
                const tileId = state.grid[y][x];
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