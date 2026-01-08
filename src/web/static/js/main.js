import { draw, loadAssets } from './render.js';
import { startGame } from './network.js';
import { initInput } from './input.js'; // <--- 1. Import this
import { state, advence_state  } from './state.js';



async function init() {
    console.log("Initializing Game...");
    
    // <--- 2. Activate the input listener
    initInput(); 

    console.log("Preloading images...");
    await loadAssets();
    
    console.log("Done. Starting game.");
    
    // Start map ID 1 (or whichever logic you prefer)
    startGame(1);

    //while (true){
//
//
    //    if (state.state === 1){
    //        await advence_state()
    //    }
    //    draw()
    //}

}

// Start the app
init();