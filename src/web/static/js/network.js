import { updateGlobalState, state } from './state.js';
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

// 3. POST: Check what buildings can be placed at (x, y)
export async function getPlaceableBuildings(x, y) {
    try {
        // Construct the payload G exactly as Python expects it:
        // G = { "game": ..., "x": ..., "y": ... }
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

        // The server returns a list of buildings (e.g. ["Wall", "Tower"])
        const buildings = await response.json();
        console.log(buildings)
        console.log()
        console.log("The response was nice :)")
        console.log(`Placeable at [${x},${y}]:`, buildings);
        return buildings;

    } catch (error) {
        console.error("Failed to fetch placeable buildings:", error);
        return []; // Return empty list on error
    }
}