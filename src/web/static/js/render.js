import { TILE_SIZE, ASSETS } from './config.js';
import { getPlaceableBuildings } from './network.js';
import { placeable_buildings, state } from './state.js';
import { transform_mat } from './transform_mat.js';

let canvas;
let ctx;

function pixel(x) {
    return x * TILE_SIZE;
}

// --- 1. ROBUST IMAGE LOADER ---
export function loadAssets() {
    const promises = [];
    for (const key in ASSETS) {
        const asset = ASSETS[key];
        
        // Only attempt load if src is defined
        if (asset.src) {
            const p = new Promise((resolve) => {
                const img = new Image();
                img.src = asset.src;
                
                // Success: Attach image to asset
                img.onload = () => {
                    asset.img = img;
                    resolve();
                };
                
                // Failure: Log error but resolve anyway (so game starts)
                img.onerror = () => {
                    console.error(`Failed to load image: ${asset.src} (using fallback color)`);
                    asset.img = null; // Ensure it remains null
                    resolve(); 
                };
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

    // --- 2. SAFETY CHECK FOR BROKEN IMAGES ---
    // We only draw the image if it exists AND has loaded successfully (width > 0)
    const isImageValid = asset.img && asset.img.complete && asset.img.naturalWidth > 0;

    if (isImageValid) {
        // Draw background floor first (for transparency)
        if (ASSETS["void"] && ASSETS["void"].color) {
            ctx.fillStyle = ASSETS["void"].color;
            ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
        }
        
        ctx.drawImage(asset.img, px, py, TILE_SIZE, TILE_SIZE);
    } else {
        // Fallback: Image is missing, broken, or loading -> Draw Color
        ctx.fillStyle = asset.color || "magenta"; // Magenta makes errors obvious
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

function setupCanvas() {
    if (!state.grid || state.grid.length === 0) return;

    const gridHeight = state.grid.length;
    const gridWidth = state.grid[0].length;
    
    const requiredWidth = gridWidth * TILE_SIZE;
    const requiredHeight = gridHeight * TILE_SIZE;

    if (!canvas) {
        canvas = document.createElement("canvas");
        
        document.body.appendChild(canvas);
        ctx = canvas.getContext("2d");
        ctx.imageSmoothingEnabled = false; 
        console.log("Canvas created dynamically");
        const container = document.getElementById("canvas-container");
        if (container) {
            container.appendChild(canvas);
        } else {
            document.body.appendChild(canvas); // Fallback au cas où
        }
    }

    if (canvas.width !== requiredWidth || canvas.height !== requiredHeight) {
        canvas.width = requiredWidth;
        canvas.height = requiredHeight;
    }
}

export function drawBuildableBuildings() {
    const grid = document.getElementById("catalog-grid");
    if (!grid) return;

    // On vide le catalogue actuel avant de le redessiner
    grid.innerHTML = "";
    
    placeable_buildings.forEach(type => {
        const asset = ASSETS[type];
        if (!asset) return; 

        // Création de l'élément conteneur
        const item = document.createElement("div");
        item.className = "catalog-item";

        // Image du sprite (on utilise src car img peut ne pas être encore chargé)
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
            state.selectedBuilding = type; // On stocke le choix dans l'état global
        };

        grid.appendChild(item);
    });
}

export function draw() {
    setupCanvas();

    if (!ctx) return; 

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw Map
    if (state.grid) {
        state.grid = transform_mat(state.grid); 
        for (let y = 0; y < state.grid.length; y++) {
            for (let x = 0; x < state.grid[y].length; x++) {
                const tileKey = state.grid[y][x]; 
                
                const asset = ASSETS[tileKey];
                
                if (asset) {
                    draw_asset(asset, x, y);
                } else {
                    // Prevent crash on unknown keys (like "entrance" before fix)
                    // console.warn(`Missing asset for key: ${tileKey}`);
                }
            }
        }
    }

    // Draw Entities
    draw_entities(state.buildings);
    draw_entities(state.treasure);
    draw_entities(state.monsters);  
    draw_entities(state.heros);

    // A changer avec les vrais batiments constructibles 
    drawBuildableBuildings(getPlaceableBuildings());
}