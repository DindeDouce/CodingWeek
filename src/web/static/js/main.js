import { draw, loadAssets } from './render.js';
import { startGame } from './network.js';
import { initInput } from './input.js'; // <--- 1. Import this
import { state, advence_state  } from './state.js';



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
    
    await startGame(1);

    // Game loop with timed state advancement
    let lastAdvanceTime = 0;
    const ADVANCE_INTERVAL = 500; // 0.5 seconds in milliseconds
    
    state.state = 1;
    const gameLoop = async (currentTime) => {
        if (state.state === 1 && currentTime - lastAdvanceTime >= ADVANCE_INTERVAL) {
            await advence_state();
            lastAdvanceTime = currentTime;
        }
        draw();
        requestAnimationFrame(gameLoop);
    };
    
    requestAnimationFrame(gameLoop); 
}

// Start the app
init();