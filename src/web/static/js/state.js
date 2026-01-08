export const state = {
    gridData: [],
    gold: 0,
    monsters: [],
    heros: [],
    buildings: [],
    treasure: []
};

// Helper to update everything at once from the server response
export function updateGlobalState(data) {
    if (data.grid) state.grid = data.grid;
    if (data.monsters) state.monsters = data.monsters;
    if (data.heros) state.heros = data.heros;
    if (data.buildings) state.buildings = data.buildings;
    if (data.treasure) state.treasure = data.treasure;
    if (data.gold !== undefined) state.gold = data.gold;
    if (data.score !== undefined) state.score = data.score;
    if (data.time_until_next_wave !== undefined) state.time_until_next_wave = data.time_until_next_wave;
    if (data.wave_clock !== undefined) state.wave_clock = data.wave_clock;
    if (data.heros_left_to_spawn !== undefined) state.heros_left_to_spawn = data.heros_left_to_spawn;
    if (data.finished !== undefined) state.finished = data.finished;
    if (data.won !== undefined) state.won = data.won;
    if (data.state) state.state = data.state;
}