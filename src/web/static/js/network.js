import { updateGlobalState } from './state.js';
import { draw } from './render.js';

// --- SIMULATION CONFIG ---
const TEST_MODE = true; // Set to false when you have a real server

export async function sendUpdate(payload) {
    if (TEST_MODE) {
        // If testing, skip the real internet request and fake it
        await mockServerDelay(100); // Fake a 100ms ping
        const fakeData = generateFakeGameLoop();
        
        updateGlobalState(fakeData);
        draw();
    } else {
        // Real Server Logic
        try {
            const response = await fetch("http://localhost:8000/game-update", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const data = await response.json();
            updateGlobalState(data);
            draw();
        } catch (err) {
            console.error("Network Error:", err);
        }
    }
}

// --- FAKE SERVER LOGIC ---
// This mimics what your Python/Node server would do
function mockServerDelay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

let tickCount = 0;

function generateFakeGameLoop() {
    tickCount++;
    
    // Logic: Move hero in a square pattern based on tickCount
    // 0-9: Right, 10-19: Down, 20-29: Left, 30-39: Up
    let x = 1, y = 1;
    const step = tickCount % 40;
    
    if (step < 10) x += step;
    else if (step < 20) { x = 10; y += (step - 10); }
    else if (step < 30) { x = 10 - (step - 20); y = 10; }
    else { y = 10 - (step - 30); }

    return {
        grid: [
            // A simple 12x12 fake grid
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
        heros: [{ type: "hero", x: x, y: y }], // Moving hero
        monsters: [{ type: "monster", x: 5, y: 5 }],
        gold: 100 + tickCount
    };
}