import { ASSETS } from './config.js';

// The single source of truth for the game data
export const state = {
    grid: [],         
    monsters: [],
    heros: [],
    buildings: [],
    treasure: [],
    gold: 1000,
    score: 0,
    time_until_next_wave: 0,
    wave_clock: 0,
    heros_left_to_spawn: 0,
    finished: false,
    won: false,
};


const nexts = []
const next_nexts = []
export let nextTick = 0
export let HasChanged = false

export function setHasChanged(value) {
    HasChanged = value;
}

// Updates state with whatever data the server sent
// Controls if we are on Title Screen, Menu, or the Game
export let onTitleScreen = true;
export let inMenu = false; 

export function setOnTitleScreen(value) {
    onTitleScreen = value;
}

export function setInMenu(value) {
    inMenu = value;
}

export const placeable_buildings = [];

export function updateGlobalState(newData) {
    Object.assign(state, newData);
}

async function add_to_nexts(){
    let state_copy =  structuredClone(state)


    if (nexts.length != 0){
        state_copy = update_with_tick(state_copy, nexts.length - 1)
    }


    const response = await fetch("http://127.0.0.1:8000/game-update", {
        method: 'POST',
        headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(state_copy)
    })


    if (!response.ok){
        throw new Error(`Response status: ${response.status}`);
    }
    const res = await response.json()
    next_nexts.splice(0,next_nexts.length,...res.changes)
}

function switch_nexts(){
    nexts.splice(0,nexts.length,...next_nexts)
}

export async function advence_state(){
    if (HasChanged){
        nexts.length = 0
        next_nexts.length = 0
        nextTick = 0
        await add_to_nexts()
        switch_nexts()
        HasChanged = false
        // Apply the first tick of new data immediately
        if (nexts.length > 0) {
            update_with_tick(state, 0)
            nextTick = 1
        }
        return
    }

    if (state.finished === true){
        return
    }
    
    // Check if we need to reset and fetch more ticks
    if (nextTick >= nexts.length){
        if (next_nexts.length == 0){
            await add_to_nexts()
        }
        switch_nexts()
        nextTick = 0
    }
    
    // Prefetch if running low on ticks
    if (nextTick === (nexts.length - 10)){
        await add_to_nexts()
    }
    
    if (nexts.length === 0){
        throw new Error(`No tick data available`);
    }
    
    if (nextTick >= nexts.length){
        throw new Error(`nextTick (${nextTick}) out of bounds for nexts (length ${nexts.length})`);
    }
    update_with_tick(state, nextTick)
    nextTick++
}

export function update_with_tick(st, next_i){
    st.buildings =   nexts[next_i].buildings
    st.heros =       nexts[next_i].heros
    st.monsters =    nexts[next_i].monsters
    st.treasure =    nexts[next_i].treasure
    st.heros_left_to_spawn = nexts[next_i].heros_left_to_spawn
    st.state = nexts[next_i].state
    st.finished = nexts[next_i].finished
    st.won = nexts[next_i].won
    st.time_until_next_wave = nexts[next_i].time_until_next_wave
    st.current_wave = nexts[next_i].current_wave
    return st
}


export function update_placeable_buildings(newData){
// 1. On vide le tableau actuel sans changer sa référence
    placeable_buildings.length = 0; 
    
    // 2. Check if this is a single building (existing) or array of new buildings
    // Server returns [building, description] for existing, [[b1, d1], [b2, d2], ...] for new
    if (Array.isArray(newData) && newData.length === 2 && !Array.isArray(newData[0])) {
        // Single existing building - mark it as existing
        placeable_buildings.push([{...newData[0], isExisting: true}, newData[1]]);
    } else if (Array.isArray(newData)) {
        // Array of placeable buildings
        placeable_buildings.push(...newData);
    }
    
    // 3. IMPORTANT : On redessine le catalogue car les données ont changé
    drawBuildableBuildings();
}

export function drawBuildableBuildings() {
    const grid = document.getElementById("catalog-grid");
    if (!grid) return;

    // On vide le catalogue actuel avant de le redessiner
    grid.innerHTML = "";

    placeable_buildings.forEach((building) => {
        const isExisting = building[0]?.isExisting === true;

        // Création de l'élément conteneur
        const item = document.createElement("div");
        item.className = "catalog-item";

        // Image du sprite (on utilise src car img peut ne pas être encore chargé)
        const img = document.createElement("img");
        const buildingAsset = ASSETS[building[0].name];
        if (buildingAsset && buildingAsset.src) {
            img.src = buildingAsset.src;
            img.alt = building[0].name;
            img.style.width = "64px";
            img.style.height = "64px";
            img.style.imageRendering = "pixelated";
            img.style.marginBottom = "8px";
        }

        // Informations (Prix, etc.) - Ajoute ces propriétés dans ton ASSETS si besoin
        const price = document.createElement("div");
        price.className = "price";
        
        if (isExisting) {
            // Show upgrade cost for existing buildings
            const currentLevel = building[0].level || 1;
            const upgradeCost = building[0].cost?.[currentLevel] || "Max";
            price.innerText = upgradeCost !== "Max" ? "Upgrade: " + upgradeCost : "Max Level";
        } else {
            price.innerText = "price: " + building[0].cost[building[0].level - 1];
        }

        const name = document.createElement("div");
        name.style.fontSize = "10px";
        name.innerText = building[0].name + (isExisting ? " (Lvl " + (building[0].level || 1) + ")" : "");

        
        const hp = document.createElement("div");
        name.style.fontSize = "10px";
        hp.innerText = ("hp: " + building[0].hp);

        // --- AJOUT DE LA DESCRIPTION ---
        const description = document.createElement("div");
        description.className = "desc";
        // On affiche la description, ou un message par défaut si elle manque
        description.innerText = building[1] || "J'aime bcp les tours d'archer et les tomates\n saucisess \n awooo";

        
        // Assemblage
        item.appendChild(img);
        item.appendChild(name);
        item.appendChild(price);
        item.appendChild(description);
        if (hp.innerText != "hp: undefined"){
            item.appendChild(hp);
        }

        // Interaction
        if (isExisting) {
            // For existing buildings, show upgrade and delete buttons
            const buttonContainer = document.createElement("div");
            buttonContainer.style.display = "flex";
            buttonContainer.style.gap = "8px";
            buttonContainer.style.marginTop = "8px";

            const currentLevel = building[0].level || 1;
            const isMaxLevel = building[0].cost?.[currentLevel] === undefined;

            const upgradeBtn = document.createElement("button");
            upgradeBtn.innerText = isMaxLevel ? "MAX" : "Upgrade";
            upgradeBtn.style.flex = "1";
            upgradeBtn.style.padding = "6px";
            upgradeBtn.style.backgroundColor = isMaxLevel ? "#95a5a6" : "#27ae60";
            upgradeBtn.style.color = "white";
            upgradeBtn.style.border = "none";
            upgradeBtn.style.borderRadius = "4px";
            upgradeBtn.style.cursor = isMaxLevel ? "not-allowed" : "pointer";
            upgradeBtn.style.transition = "background-color 0.2s";
            upgradeBtn.disabled = isMaxLevel;
            
            if (!isMaxLevel) {
                upgradeBtn.onmouseenter = () => { upgradeBtn.style.backgroundColor = "#229954"; };
                upgradeBtn.onmouseleave = () => { upgradeBtn.style.backgroundColor = "#27ae60"; };
            }
            
            upgradeBtn.onclick = async () => {
                if (isMaxLevel) return;
                const pos = state.selectedPos;
                if (!pos) return;
                try {
                    const response = await fetch('/upgrade_building', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
                        body: JSON.stringify({ game: state, x: pos.x, y: pos.y })
                    });
                    if (!response.ok) throw new Error(`Server Error: ${response.status}`);
                    const newData = await response.json();
                    updateGlobalState(newData);
                    setHasChanged(true);
                    state.selectedPos = null;
                    placeable_buildings.length = 0;
                    drawBuildableBuildings();
                } catch (error) {
                    console.error('Failed to upgrade building:', error);
                }
            };

            const deleteBtn = document.createElement("button");
            deleteBtn.innerText = "Delete";
            deleteBtn.style.flex = "1";
            deleteBtn.style.padding = "6px";
            deleteBtn.style.backgroundColor = "#e74c3c";
            deleteBtn.style.color = "white";
            deleteBtn.style.border = "none";
            deleteBtn.style.borderRadius = "4px";
            deleteBtn.style.cursor = "pointer";
            deleteBtn.style.transition = "background-color 0.2s";
            deleteBtn.onmouseenter = () => { deleteBtn.style.backgroundColor = "#c0392b"; };
            deleteBtn.onmouseleave = () => { deleteBtn.style.backgroundColor = "#e74c3c"; };
            deleteBtn.onclick = async () => {
                const pos = state.selectedPos;
                if (!pos) return;
                try {
                    const response = await fetch('/delete_building', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
                        body: JSON.stringify({ game: state, x: pos.x, y: pos.y })
                    });
                    if (!response.ok) throw new Error(`Server Error: ${response.status}`);
                    const newData = await response.json();
                    updateGlobalState(newData);
                    setHasChanged(true);
                    state.selectedPos = null;
                    placeable_buildings.length = 0;
                    drawBuildableBuildings();
                } catch (error) {
                    console.error('Failed to delete building:', error);
                }
            };

            buttonContainer.appendChild(upgradeBtn);
            buttonContainer.appendChild(deleteBtn);
            item.appendChild(buttonContainer);
        } else {
            // For new buildings, keep the click-to-place behavior
            item.onclick = async () => {
                const selectedName = building[0]?.name;
                console.log(`Bâtiment sélectionné : ${selectedName}`);
                state.selectedBuilding = selectedName;

                const pos = state.selectedPos;
                if (!pos) {
                    console.warn('No grid position selected for placement.');
                    return;
                }

                try {
                    const response = await fetch('/place_building', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                            'Accept': 'application/json'
                        },
                        body: JSON.stringify({
                            game: state,
                            building: selectedName,
                            x: pos.x,
                            y: pos.y
                        })
                    });

                    if (!response.ok) throw new Error(`Server Error: ${response.status}`);
                    const newData = await response.json();
                    updateGlobalState(newData);
                    setHasChanged(true);
                    state.selectedPos = null;
                    placeable_buildings.length = 0;
                    drawBuildableBuildings();
                } catch (error) {
                    console.error('Failed to place building:', error);
                }
            };
        }

        grid.appendChild(item);
    });
}
