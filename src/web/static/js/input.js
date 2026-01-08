import { TILE_SIZE } from './config.js';
import { getPlaceableBuildings } from './network.js'; 
import { inMenu } from './state.js'; 
import { MENU_CONFIG } from './render.js'; 

// We accept a callback function: onStartGame
export function initInput(onStartGame) {
    console.log("Input system initialized.");

    document.addEventListener("click", (event) => {
        const canvas = document.querySelector("canvas");
        if (!canvas || event.target !== canvas) return;

        const rect = canvas.getBoundingClientRect();
        const mouseX = event.clientX - rect.left;
        const mouseY = event.clientY - rect.top;

        // --- MENU LOGIC ---
        if (inMenu) {
            MENU_CONFIG.buttons.forEach(btn => {
                if (mouseX >= btn.x && mouseX <= btn.x + btn.w &&
                    mouseY >= btn.y && mouseY <= btn.y + btn.h) {
                    
                    console.log(`Menu Clicked: Level ${btn.id}`);
                    
                    // CALL THE CALLBACK provided by main.js
                    if (onStartGame) {
                        onStartGame(btn.id);
                    }
                }
            });
            return;
        }

        // --- GAME LOGIC ---
        const gridX = Math.floor(mouseX / TILE_SIZE);
        const gridY = Math.floor(mouseY / TILE_SIZE);
        getPlaceableBuildings(gridX, gridY);
    });
}