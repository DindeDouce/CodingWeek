import { updateGlobalState, state, update_placeable_buildings } from './state.js';
import { draw, loadAssets } from './render.js';

// 1. GET: Fetch initial game state from server
export async function startGame(mapId) {
    try {
        console.log("Loading assets...");
        await loadAssets(); 
        
        console.log(`Fetching game map: ${mapId}...`);
        const response = await fetch(`/get-startup-game/${mapId}`, {
            method: "GET",
            headers: { "Accept": "application/json" }
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        const data = await response.json();
        updateGlobalState(data);
        draw();
        
        console.log("Game started successfully.");

    } catch (error) {
        console.error("Failed to start game:", error);
    }
}

// 2. POST: Send the current state back to the server
export async function sendUpdate() {
    try {
        console.log("Sending state to server...");

        const response = await fetch(`/update-game-state`, {
            method: "POST", 
            headers: { 
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify(state) 
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        const newData = await response.json();
        updateGlobalState(newData);
        draw();

    } catch (error) {
        console.error("Failed to send update:", error);
    }
}

export async function getPlaceableBuildings(x, y) {
    try {
        const payload = {
            game: state,
            x: x,
            y: y
        };

        const response = await fetch("/get_building_placable", {
            method: "POST",
            headers: { 
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        const buildings = await response.json();
        
        // --- IMPROVED LOGGING ---
        console.log(`Current Gold: ${state.gold}`);
        console.log(`Placeable at [${x},${y}]:`);

        if (buildings.length > 0) {
            // Option 1: Prints a beautiful spreadsheet-like table
            console.table(buildings); 

            // Option 2: Prints the raw structure as text (good if objects have deep nesting)
            console.log(JSON.stringify(buildings, null, 2));
        } else {
            console.log("No buildings available (Array is empty).");
        }
        
        update_placeable_buildings(buildings);

    } catch (error) {
        console.error("Failed to fetch placeable buildings:", error);
        return []; 
    }
}