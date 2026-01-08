import { updateGlobalState, state } from './state.js';
import { draw } from './render.js';
import { loadAssets } from './render.js';

// 1. GET: Fetch initial game state from server
export async function startGame(mapId) {
    try {
        console.log("Loading assets...");
        await loadAssets(); // Wait for images before starting
        
        console.log(`Fetching game map: ${mapId}...`);
        // Note: Removing the domain allows it to work on localhost and 127.0.0.1
        const response = await fetch(`/get-startup-game/${mapId}`, {
            method: "GET",
            headers: { "Accept": "application/json" }
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        const data = await response.json();

        // STORE: Save the server data into our local state
        updateGlobalState(data);

        // DRAW: Render the new state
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

        // Example: Sending the state to an endpoint (adjust URL as needed)
        const response = await fetch(`/update-game-state`, {
            method: "POST", // POST is used when sending data
            headers: { 
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            // This turns your JS state object into a JSON string to send
            body: JSON.stringify(state) 
        });

        if (!response.ok) throw new Error(`Server Error: ${response.status}`);

        // If the server sends back a NEW state after processing:
        const newData = await response.json();
        
        // Update and Redraw
        updateGlobalState(newData);
        draw();

    } catch (error) {
        console.error("Failed to send update:", error);
    }
}