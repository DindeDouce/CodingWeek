import { loadAssets, draw } from './render.js';
import { startGame } from './network.js'; // startGame is imported HERE
import { initInput } from './input.js';

async function init() {
    console.log("Initializing Application...");
    
    // 1. Define what happens when a level is chosen
    const handleLevelSelection = (levelId) => {
        console.log(`Main.js received request to start Level ${levelId}`);
        startGame(levelId);
    };

    // 2. Pass that logic to the input system
    initInput(handleLevelSelection); 

    console.log("Preloading images...");
    await loadAssets();
    
    console.log("Assets loaded. Displaying Main Menu.");
    
    // 3. Draw the menu
    draw(); 
}

// Start the app
init();