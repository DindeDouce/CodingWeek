import { loadAssets } from './render.js';
import { startGame } from './network.js';
import { initInput } from './input.js'; // <--- 1. Import this

async function init() {
    //console.log("Initializing Game...");
    
    // <--- 2. Activate the input listener
    initInput(); 

    //console.log("Preloading images...");
    await loadAssets();
    
    //console.log("Done. Starting game.");
    
    // Start map ID 1 (or whichever logic you prefer)
    startGame(3);
}

// Start the app
init();