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

// Controls if we are in the Menu or the Game
// Must be 'let' so we can change it, and 'true' so we start on the menu.
export let inMenu = true; 

export function setInMenu(value) {
    inMenu = value;
}

export const placeable_buildings = [];

export function updateGlobalState(newData) {
   Object.assign(state, newData);
}

export function update_placeable_buildings(newData){
    placeable_buildings.length = 0;
    if (Array.isArray(newData)) {
        placeable_buildings.push(...newData);
    }
}