import { updateGlobalState, state, update_placeable_buildings, setInMenu } from './state.js';
import { draw, loadAssets } from './render.js';

export async function startGame(mapId) {
    try {
        //console.log("Loading assets...");
        await loadAssets(); 
        
        //console.log(`Fetching game map: ${mapId}...`);
        const response = await fetch(`/get-startup-game/${mapId}`, {
            method: "GET",
            headers: { "Accept": "application/json" }
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        const data = await response.json();
        updateGlobalState(data);

        // --- IMPORTANT: Tell state we are no longer in menu ---
        setInMenu(false); 
        // -----------------------------------------------------

        draw();
        
        //console.log("Game started successfully.");

    } catch (error) {
        console.error("Failed to start game:", error);
    }
}

// 2. POST: Send the current state back to the server
export async function sendUpdate() {
    try {
        //console.log("Sending state to server...");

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


// 3. POST: Get buildings (Logs and updates global state only)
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
        
        // --- LOGGING ONLY ---
        //console.log(`Current Gold: ${state.gold}`);
        //console.log(`Placeable at [${x},${y}]:`);
/* 
        if (buildings.length > 0) {
            console.table(buildings); 
            // console.log(JSON.stringify(buildings, null, 2)); // Uncomment for raw text
        } else {
            console.log("No buildings available (Array is empty).");
        } */
        
        // Update the global shared list
        update_placeable_buildings(buildings);

        // No return statement needed

    } catch (error) {
        console.error("Failed to fetch placeable buildings:", error);
    }
}