import { draw, loadAssets, loadMapList } from './render.js';
import { startGame } from './network.js';
import { initInput } from './input.js'; // <--- 1. Import this
import { state, advence_state  } from './state.js';



async function init() {
    console.log("Initializing Application...");
    
    const handleLevelSelection = async (levelId) => {
        console.log(`Main.js received request to start Level ${levelId}`);
        await startGame(levelId);
        state.time_until_next_wave = 15;
        state.state = 0;
    };

    initInput(handleLevelSelection); 

    //console.log("Preloading images...");
    await loadAssets();
    await loadMapList();
    
    console.log("Assets loaded. Displaying Main Menu.");
    
    let lastAdvanceTime = 0;
    const ADVANCE_INTERVAL = 500; // 0.5 seconds in milliseconds
    let lastCountdownTime = 0;
    const COUNTDOWN_INTERVAL = 1000; // 1 second in milliseconds

            

    const gameLoop = async (currentTime) => {
        console.log("state.time_until_next_wave:", state.time_until_next_wave, "state.state:", state.state); 
        // Decrease countdown every second during building phase
        if (!state.finished && state.state === 0) {
            if (currentTime - lastCountdownTime >= COUNTDOWN_INTERVAL) {
                if (typeof state.time_until_next_wave === 'number' && state.time_until_next_wave > 0) {
                    state.time_until_next_wave -= 1;
                }
                lastCountdownTime = currentTime;
            }
        }
        if ((!state.finished) && ((state.state === 1 && currentTime - lastAdvanceTime >= ADVANCE_INTERVAL) || (state.time_until_next_wave <= 0 && state.state === 0))) {
            console.log("Advancing game state...");
            await advence_state();
            state.state = 0;
            lastAdvanceTime = currentTime;
        }
        draw();
        requestAnimationFrame(gameLoop);
    };
    
    requestAnimationFrame(gameLoop); 
}

// Start the app
init();