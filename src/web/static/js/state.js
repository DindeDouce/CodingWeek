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

export const placeable_buildings = []

// Updates state with whatever data the server sent
export function updateGlobalState(newData) {
   Object.assign(state, newData);
}

export function update_placeable_buildings(newData){
    Object.assign(placeable_buildings, newData)
}