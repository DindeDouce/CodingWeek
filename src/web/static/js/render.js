import { TILE_SIZE, ASSETS } from './config.js';
import { placeable_buildings, state, inMenu } from './state.js'; // Import inMenu
import { transform_mat } from './transform_mat.js';

let canvas;
let ctx;

// Define Menu Buttons here so we can draw them and click them
export const MENU_CONFIG = {
    width: 800,
    height: 600,
    buttons: [
        { label: "Level 1", id: 1, x: 300, y: 200, w: 200, h: 50 },
        { label: "Level 2", id: 2, x: 300, y: 300, w: 200, h: 50 },
        { label: "Level 3", id: 3, x: 300, y: 400, w: 200, h: 50 }
    ]
};

function pixel(x) { return x * TILE_SIZE; }

export function loadAssets() {
    const promises = [];
    for (const key in ASSETS) {
        const asset = ASSETS[key];
        if (asset.src) {
            const p = new Promise((resolve) => {
                const img = new Image();
                img.src = asset.src;
                img.onload = () => { asset.img = img; resolve(); };
                img.onerror = () => { console.error(`Failed: ${asset.src}`); asset.img = null; resolve(); };
            });
            promises.push(p);
        }
    }
    return Promise.all(promises);
}

function draw_asset(asset, gridX, gridY) {
    if (!asset) return;
    const px = pixel(gridX);
    const py = pixel(gridY);
    const isImageValid = asset.img && asset.img.complete && asset.img.naturalWidth > 0;

    if (isImageValid) {
        if (ASSETS["void"] && ASSETS["void"].color) {
            ctx.fillStyle = ASSETS["void"].color;
            ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
        }
        ctx.drawImage(asset.img, px, py, TILE_SIZE, TILE_SIZE);
    } else {
        ctx.fillStyle = asset.color || "magenta";
        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    }
}

function draw_entities(list) {
    if (!list) return;
    list.forEach(entity => {
        const asset = ASSETS[entity.type];
        if (asset) draw_asset(asset, entity.x, entity.y);
    });
}

function setupCanvas() {
    let w, h;

    // Determine size based on state
    if (inMenu) {
        w = MENU_CONFIG.width;
        h = MENU_CONFIG.height;
    } else {
        // Game size
        if (!state.grid || state.grid.length === 0) return;
        h = state.grid.length * TILE_SIZE;
        w = state.grid[0].length * TILE_SIZE;
    }

    if (!canvas) {
        canvas = document.createElement("canvas");
        document.body.appendChild(canvas);
        ctx = canvas.getContext("2d");
        ctx.imageSmoothingEnabled = false;
        
        const container = document.getElementById("canvas-container");
        if (container) container.appendChild(canvas);
        else document.body.appendChild(canvas);
    }

    // Resize if needed
    if (canvas.width !== w || canvas.height !== h) {
        canvas.width = w;
        canvas.height = h;
    }
}

export function drawMainMenu() {
    setupCanvas(); 
    if (!ctx) return;

    // Draw Background
    ctx.fillStyle = "#2c3e50";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw Title
    ctx.fillStyle = "#ecf0f1";
    ctx.font = "40px Arial";
    ctx.textAlign = "center";
    ctx.fillText("TOWER DEFENSE", canvas.width / 2, 100);

    // Draw Buttons
    ctx.font = "20px Arial";
    MENU_CONFIG.buttons.forEach(btn => {
        // Box
        ctx.fillStyle = "#e67e22";
        ctx.fillRect(btn.x, btn.y, btn.w, btn.h);
        // Border
        ctx.strokeStyle = "#d35400";
        ctx.lineWidth = 2;
        ctx.strokeRect(btn.x, btn.y, btn.w, btn.h);
        // Text
        ctx.fillStyle = "white";
        ctx.fillText(btn.label, btn.x + btn.w / 2, btn.y + 32);
    });
}

export function drawBuildableBuildings() {
    const grid = document.getElementById("catalog-grid");
    if (!grid) return;
    grid.innerHTML = "";
    
    placeable_buildings.forEach(type => {
        const asset = ASSETS[type];
        if (!asset) return; 

        const item = document.createElement("div");
        item.className = "catalog-item";

        const img = document.createElement("img");
        img.src = asset.src;
        img.width = 32; 
        img.height = 32;

        // Informations (Prix, etc.) - Ajoute ces propriétés dans ton ASSETS si besoin
        const price = document.createElement("div");
        price.className = "price";
        price.innerText = asset[0].cost[asset[0][level - 1]];

        const name = document.createElement("div");
        name.style.fontSize = "10px";
        name.innerText = asset[0].name;

        const hp = document.createElement("div");
        name.style.fontSize = "10px";
        hp.innerText = asset[0].hp || 0

        // --- AJOUT DE LA DESCRIPTION ---
        const description = document.createElement("div");
        description.className = "desc";
        // On affiche la description, ou un message par défaut si elle manque
        description.innerText = asset[1] || "J'aime bcp les tours d'archer et les tomates\n saucisess \n awooo";

        
        // Assemblage
        item.appendChild(img);
        item.appendChild(name);
        item.appendChild(price);
        item.appendChild(description);
        if (hp.innerText != 0){
            item.appendChild(hp);
        }

        // Interaction
        item.onclick = () => {
            console.log(`Bâtiment sélectionné : ${type}`);
            state.selectedBuilding = type; 
        };
        grid.appendChild(item);
    });
}

export function drawGameInfo() {
    let infoBar = document.getElementById("info-bar");
    if (!infoBar) {
        infoBar = document.createElement("div");
        infoBar.id = "info-bar";
        infoBar.style.position = "fixed";
        infoBar.style.top = "12px";
        infoBar.style.right = "12px";
        infoBar.style.padding = "12px 16px";
        infoBar.style.background = "rgba(0, 0, 0, 0.82)";
        infoBar.style.color = "#ecf0f1";
        infoBar.style.fontFamily = "Arial, sans-serif";
        infoBar.style.border = "1px solid #f1c40f";
        infoBar.style.borderRadius = "6px";
        infoBar.style.display = "flex";
        infoBar.style.flexDirection = "column";
        infoBar.style.gap = "8px";
        infoBar.style.zIndex = "999";
        document.body.appendChild(infoBar);
    }
    
    const rawSeconds = Math.max(0, Math.ceil(state.time_until_next_wave ?? 0));
    const seconds = rawSeconds;
    const mm = String(Math.floor(seconds / 60)).padStart(2, "0");
    const ss = String(seconds % 60).padStart(2, "0");
    const timerText = seconds === 0 ? "Wave in progress" : `${mm}:${ss}`;

    const totalWaves = Array.isArray(state.waves) ? state.waves.length : null;
    const currentWaveIndex = typeof state.current_wave === "number" ? state.current_wave : 0;
    const waveLabel = totalWaves !== null ? `Wave ${currentWaveIndex + 1} / ${totalWaves}` : "Wave: N/A";

    infoBar.innerHTML = `
        <div style="font-size: 28px; font-weight: 700; letter-spacing: 1px; text-align: center;">${timerText}</div>
        <div style="display: flex; flex-direction: column; gap: 4px; font-size: 18px; font-weight: 600;">
                <span>${waveLabel}</span>
                <span>Gold: ${state.gold}</span>
                <span>Score: ${state.score}</span>
        </div>
    `;
}

// --- MAIN DRAW FUNCTION ---
export function draw() {
    // 1. Check if we are in the Menu
    if (inMenu) {
        drawMainMenu();
        return;
    }

    // 2. Otherwise, draw the Game
    setupCanvas();
    if (!ctx) return; 

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    if (state.grid) {
        state.grid = transform_mat(state.grid); 
        for (let y = 0; y < state.grid.length; y++) {
            for (let x = 0; x < state.grid[y].length; x++) {
                const tileKey = state.grid[y][x]; 
                const asset = ASSETS[tileKey];
                if (asset) draw_asset(asset, x, y);
            }
        }
    }

    draw_entities(state.buildings);
    draw_entities(state.treasure);
    draw_entities(state.monsters);  
    draw_entities(state.heros);
    drawGameInfo();
    
    drawBuildableBuildings();
}