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
    if (data.grid) state.gridData = data.grid;
    if (data.gold) state.gold = data.gold;
    if (data.monsters) state.monsters = data.monsters;
    if (data.heros) state.heros = data.heros;
    if (data.buildings) state.buildings = data.buildings;
}