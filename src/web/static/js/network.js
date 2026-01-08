import { updateGlobalState } from './state.js';
import { draw } from './render.js';

// --- SIMULATION CONFIG ---
const TEST_MODE = false; // Set to false when your Python server is running

/**
 * Call this once when the user selects a map or starts the game.
 * Connects to: @app.get("/get-startup-game/{id}")
 */
export async function startGame(mapId) {
    if (TEST_MODE) {
        console.log("HERE");
        console.log(`[TEST] Starting game with Map ID: ${mapId}`);
        await mockServerDelay(100);
        const fakeData = generateFakeGameLoop(); // Initial state
        updateGlobalState(fakeData);
        draw();
    } else {
        // Real Server Logic for Startup
        try {
            console.log("ICI");
            const response = await fetch(`/get-startup-game/${mapId}`, {
                method: "GET", 
                headers: { "Accept": "application/json" }
            });

            if (!response.ok) throw new Error(`Startup HTTP error: ${response.status}`);
            
            const data = await response.json();
            updateGlobalState(data);
            console.log("LA")
            draw();
            console.log("ICI2")
        } catch (err) {
            console.error("Startup Error:", err);
        }
    }
}

/**
 * Call this inside your game loop (e.g., every tick).
 * Connects to: @app.get("/game-update/{num_gens}")
 */
export async function sendUpdate(payload) {
    // Extract num_gens from payload, default to 1 if missing
    const numGens = payload.num_gens || 1;

    if (TEST_MODE) {
        await mockServerDelay(100);
        const fakeData = generateFakeGameLoop();
        updateGlobalState(fakeData);
        draw();
    } else {
        // Real Server Logic for Updates
        try {
            // We use GET and pass variables in the URL path, not the body
            const response = await fetch(`http://localhost:8000/game-update/${numGens}`, {
                method: "GET",
                headers: { "Accept": "application/json" }
            });

            if (!response.ok) throw new Error(`Update HTTP error: ${response.status}`);

            const data = await response.json();
            updateGlobalState(data);
            draw();
        } catch (err) {
            console.error("Network Error:", err);
        }
    }
}

// --- FAKE SERVER LOGIC (UNCHANGED) ---
function mockServerDelay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

let tickCount = 0;

function generateFakeGameLoop() {
    tickCount++;
    
    // Logic: Move hero in a square pattern based on tickCount
    let x = 1, y = 1;
    const step = tickCount % 40;
    
    if (step < 10) x += step;
    else if (step < 20) { x = 10; y += (step - 10); }
    else if (step < 30) { x = 10 - (step - 20); y = 10; }
    else { y = 10 - (step - 30); }

    return {
        grid: [
            [1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,2,2,2,0,0,0,0,0,1],
            [1,0,0,2,3,2,0,0,0,0,0,1],
            [1,0,0,2,2,2,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1]
        ],
        heros: [{ type: "hero", x: x, y: y }],
        monsters: [{ type: "monster", x: 5, y: 5 }],
        gold: 100 + tickCount
    };
}