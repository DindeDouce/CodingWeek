import { TILE_SIZE, ASSETS } from './config.js';
import { placeable_buildings, state, inMenu, onTitleScreen } from './state.js';
import { transform_mat } from './transform_mat.js';

let canvas;
let ctx;

let MAP_LIST = [];
const TILE_PREVIEW_COLORS = {
    void: "#2c3e50",
    wall: "#7f8c8d",
    floor: "#95a5a6",
    building: "#3498db",
    treasure: "#f1c40f",
    entrance: "#e74c3c"
};


export function getMenuCards() {
    return MAP_LIST;
}

let hoveredStaticButtonId = null;
export function setHoveredStaticButton(id) {
    hoveredStaticButtonId = id;
}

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

export async function loadMapList() {
    try {
        const resp = await fetch('/list-maps');
        if (!resp.ok) throw new Error('Failed to load map list');
        MAP_LIST = await resp.json();
    } catch (err) {
        console.error('Error loading map list', err);
        MAP_LIST = [];
    }
}

function draw_asset(asset, gridX, gridY) {
    if (!asset) return;
    const px = pixel(gridX);
    const py = pixel(gridY);
    const isImageValid = asset.img && asset.img.complete && asset.img.naturalWidth > 0;

    if (isImageValid) {
        ctx.drawImage(asset.img, px, py, TILE_SIZE, TILE_SIZE);
    } else {
        console.warn(`Asset image missing or failed to load for key: ${asset.src}`);
        ctx.fillStyle = asset.color || "magenta";
        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
    }
}

function draw_entities(list) {
    if (!list) return;
    list.forEach(entity => {
        // Fallback to generic building sprite if specific asset is missing
        const asset = ASSETS[entity?.name] || (entity && Object.prototype.hasOwnProperty.call(entity, 'level') ? ASSETS['building'] : null);
        if (!asset) return;
        draw_asset(asset, entity.position[1], entity.position[0]);

        if (entity.hp !== undefined && entity.maxhp !== undefined) {
            const hpPercent = Math.max(0, Math.min(1, entity.hp / entity.maxhp));
            const barWidth = TILE_SIZE - 4;
            const barHeight = 6;
            const barX = pixel(entity.position[1]) + 2;
            const barY = pixel(entity.position[0]) + TILE_SIZE - barHeight - 2;
            draw_hp_bar(barX, barY, barWidth, barHeight, hpPercent);
        }
    });
}

function draw_hp_bar(x, y, width, height, percent) {
    const barWidth = width;
    const barHeight = height;
    const filledWidth = Math.max(0, Math.min(barWidth, barWidth * percent));

    // Background
    ctx.fillStyle = 'red';
    ctx.fillRect(x, y, barWidth, barHeight);

    // Filled portion
    ctx.fillStyle = 'green';
    ctx.fillRect(x, y, filledWidth, barHeight);

    // Border
    ctx.strokeStyle = 'black';
    ctx.lineWidth = 1;
    ctx.strokeRect(x, y, barWidth, barHeight);
}

function setupCanvas() {
    let w, h;

    // Determine size based on state
    if (onTitleScreen) {
        w = 800;
        h = 800;
    } else if (inMenu) {
        const cardsPerRow = 3;
        const cardW = 220;
        const cardH = 200;
        const startX = 80;
        const startY = 140;
        const gap = 30;
        const rows = Math.max(1, Math.ceil(MAP_LIST.length / cardsPerRow));
        w = Math.max(MENU_CONFIG.width, startX * 2 + cardsPerRow * cardW + (cardsPerRow - 1) * gap);
        h = Math.max(MENU_CONFIG.height, startY + rows * cardH + (rows - 1) * gap + 40);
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

export function drawTitleScreen() {
    // Hide catalogue on title screen
    const catalogue = document.getElementById("catalog-container");
    if (catalogue) catalogue.style.display = "none";

    setupCanvas();
    if (!ctx) return;

    // Draw background
    ctx.fillStyle = "#000000";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw title image - fit entire image within canvas (contain mode)
    const titleAsset = ASSETS["title"];
    if (titleAsset && titleAsset.img && titleAsset.img.complete) {
        const imgWidth = titleAsset.img.width;
        const imgHeight = titleAsset.img.height;
        const canvasRatio = canvas.width / canvas.height;
        const imgRatio = imgWidth / imgHeight;
        
        let drawWidth, drawHeight, drawX, drawY;
        
        // Scale to fit entirely within the canvas (contain mode - shows full image)
        if (canvasRatio > imgRatio) {
            // Canvas is wider - fit to height
            drawHeight = canvas.height;
            drawWidth = canvas.height * imgRatio;
            drawX = (canvas.width - drawWidth) / 2;
            drawY = 0;
        } else {
            // Canvas is taller - fit to width
            drawWidth = canvas.width;
            drawHeight = canvas.width / imgRatio;
            drawX = 0;
            drawY = (canvas.height - drawHeight) / 2;
        }
        
        ctx.drawImage(titleAsset.img, drawX, drawY, drawWidth, drawHeight);
    }

    // Create or update text element under canvas
    let titleText = document.getElementById("title-text");
    if (!titleText) {
        titleText = document.createElement("div");
        titleText.id = "title-text";
        titleText.style.position = "fixed";
        titleText.style.color = "#ecf0f1";
        titleText.style.fontSize = "24px";
        titleText.style.fontFamily = "Arial, sans-serif";
        titleText.style.textAlign = "center";
        titleText.style.width = "100%";
        titleText.style.marginTop = "20px";
        titleText.innerText = "Click anywhere to start";
        
        const container = document.getElementById("canvas-container");
        if (container) {
            container.appendChild(titleText);
        } else {
            document.body.appendChild(titleText);
        }
    }
    titleText.style.display = "block";
}

export function drawMainMenu() {
    // Hide title text when leaving title screen
    const titleText = document.getElementById("title-text");
    if (titleText) {
        titleText.style.display = "none";
    }

    // Hide catalogue on menu screen
    const catalogue = document.getElementById("catalog-container");
    if (catalogue) catalogue.style.display = "none";
    
    setupCanvas();
    setupCanvas(); 
    if (!ctx) return;

    // Draw Background
    ctx.fillStyle = "#2c3e50";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw Title
    ctx.fillStyle = "#ecf0f1";
    ctx.font = "40px Arial";
    ctx.textAlign = "center";
    ctx.fillText("SUNKEN TREASURE CHEST", canvas.width / 2, 80);

    // If dynamic map list is available, render cards; otherwise fallback to static buttons
    if (MAP_LIST && MAP_LIST.length > 0) {
        const cardsPerRow = 3;
        const cardW = 220;
        const cardH = 200;
        const startX = 80;
        const startY = 140;
        const gap = 30;
        ctx.font = "16px Arial";
        ctx.textAlign = "center";

        MAP_LIST.forEach((map, idx) => {
            const row = Math.floor(idx / cardsPerRow);
            const col = idx % cardsPerRow;
            const x = startX + col * (cardW + gap);
            const y = startY + row * (cardH + gap);

            // Card background
            const isHover = !!map._hover;
            ctx.fillStyle = isHover ? "#3b536b" : "#34495e";
            ctx.fillRect(x, y, cardW, cardH);
            ctx.strokeStyle = isHover ? "#ffd166" : "#f39c12";
            ctx.lineWidth = isHover ? 3 : 2;
            ctx.strokeRect(x, y, cardW, cardH);

            

            // Map name
            ctx.fillStyle = isHover ? "#ffffff" : "#ecf0f1";
            ctx.fillText(map.name || `Level ${map.id}`, x + cardW / 2, y + 22);
            ctx.font = "12px Arial";
            ctx.fillText(`Waves: ${map.nb_waves ?? 'N/A'}`, x + cardW / 2, y + 40);

            // Preview grid
            const previewSize = 140;
            const grid = map.grid || [];
            const rows = grid.length;
            const cols = rows > 0 ? grid[0].length : 0;
            const cellSize = rows && cols ? Math.min(previewSize / rows, previewSize / cols) : 0;
            const offsetX = x + (cardW - cellSize * cols) / 2;
            const offsetY = y + 50;

            for (let r = 0; r < rows; r++) {
                for (let c = 0; c < cols; c++) {
                    const key = grid[r][c];
                    const color = TILE_PREVIEW_COLORS[key] || "#7f8c8d";
                    ctx.fillStyle = color;
                    ctx.fillRect(offsetX + c * cellSize, offsetY + r * cellSize, cellSize, cellSize);
                }
            }

            // Store clickable area on the card for input handling
            map._card = { x, y, w: cardW, h: cardH };
            if (isHover) {
                ctx.font = "12px Arial";
                ctx.fillStyle = "#ecf0f1";
                ctx.fillText("Click to start", x + cardW / 2, y + cardH - 12);
            }
        });
    } else {
        ctx.font = "20px Arial";
        ctx.textAlign = "center";
        MENU_CONFIG.buttons.forEach(btn => {
            const isHover = hoveredStaticButtonId === btn.id;
            ctx.fillStyle = isHover ? "#f39c12" : "#e67e22";
            ctx.fillRect(btn.x, btn.y, btn.w, btn.h);
            ctx.strokeStyle = isHover ? "#ffd166" : "#d35400";
            ctx.lineWidth = isHover ? 3 : 2;
            ctx.strokeRect(btn.x, btn.y, btn.w, btn.h);
            
            ctx.fillStyle = "white";
            ctx.fillText(btn.label, btn.x + btn.w / 2, btn.y + 32);
        });
    }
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
    const waveLabel = totalWaves !== null ? `Wave ${currentWaveIndex} / ${totalWaves}` : "Wave: N/A";

    infoBar.innerHTML = `
        <div style="font-size: 28px; font-weight: 700; letter-spacing: 1px; text-align: center;">${timerText}</div>
        <div style="display: flex; flex-direction: column; gap: 4px; font-size: 18px; font-weight: 600;">
                <span>${waveLabel}</span>
                <span>Gold: ${state.gold}</span>
                <span>Score: ${state.score}</span>
        </div>
    `;
}

export function draw_gems(treasure, treasure_pos) {
    if (!treasure) return;
    treasure.forEach(jewel => {
        if (jewel.position[0] == treasure_pos[0] && jewel.position[1] == treasure_pos[1]) return;
        const asset = ASSETS["jewel"];
        if (!asset) return;
        console.log("Drawing jewel at", jewel.position);
        draw_asset(asset, jewel.position[1], jewel.position[0]);
    });
}

// --- MAIN DRAW FUNCTION ---
export function draw() {
    // 1. Check if we are on the title screen
    if (onTitleScreen) {
        drawTitleScreen();
        return;
    }

    // 2. Check if we are in the Menu
    if (inMenu) {
        drawMainMenu();
        return;
    }

    // 3. Otherwise, draw the Game
    // Show catalogue during game
    const catalogue = document.getElementById("catalog-container");
    if (catalogue) catalogue.style.display = "block";

    setupCanvas();
    if (!ctx) return; 

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    var treasure_pos = [0, 0];
    if (state.grid) {
        const to_draw = transform_mat(state.grid); 
        for (let y = 0; y < to_draw.length; y++) {
            for (let x = 0; x < to_draw[y].length; x++) {
                const tileKey = to_draw[y][x]; 
                const asset = ASSETS[tileKey];
                if (asset) draw_asset(asset, x, y);

                if (tileKey === "treasure") {
                    treasure_pos = [y, x];
                }
            }
        }
    }

    // Show the number of gems left under treasure
    if (state.treasure) {
        ctx.fillStyle = "white";
        ctx.font = "16px Arial";
        ctx.textAlign = "center";
        const textX = pixel(treasure_pos[1]) + TILE_SIZE / 2;
        const textY = pixel(treasure_pos[0]) + TILE_SIZE / 2 + 6; // +6 to vertically center better
        var n = 0;
        for (let i = 0; i < state.treasure.length; i++) {
            const jewel = state.treasure[i];
            if (jewel.position[0] == treasure_pos[0] && jewel.position[1] == treasure_pos[1]) {
                n += 1;
            }
        }
        ctx.fillText(`${n}`, textX, textY);
    }

    draw_entities(state.buildings);
    draw_gems(state.treasure, treasure_pos);
    draw_entities(state.monsters);  
    draw_entities(state.heros);
    
    drawGameInfo();
    // Highlight selected tile when catalog is open
    if (state.selectedPos && Array.isArray(placeable_buildings) && placeable_buildings.length > 0) {
        const { x, y } = state.selectedPos;
        ctx.save();
        ctx.strokeStyle = '#ff0000';
        ctx.lineWidth = 3;
        ctx.setLineDash([6, 4]);
        ctx.strokeRect(x * TILE_SIZE + 1.5, y * TILE_SIZE + 1.5, TILE_SIZE - 3, TILE_SIZE - 3);
        ctx.restore();
    }
    
}