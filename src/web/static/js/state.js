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
// Updates state with whatever data the server sent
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

async function add_to_nexts(){
    console.log("ADD TO NEXTS_NEXTS")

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
    console.log("LENGTH TEST:",next_nexts,next_nexts.length)
}

function switch_nexts(){
    console.log("SWITCH")
    nexts.splice(0,nexts.length,...next_nexts)
    console.log("LENGTH NEXT",nexts,nexts.length)
}

export async function advence_state(){
    console.log("NEXTS",nexts,nexts.length)
    console.log("NEXTS_NEXTS",next_nexts,next_nexts.length)
    console.log(nextTick)


    if (HasChanged){
        nexts.length = 0
        await add_to_nexts()
        switch_nexts()
        HasChanged = false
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
    
    console.log("UPDATED_WITH:",nextTick)
    update_with_tick(state, nextTick)
    nextTick++
}

export function update_with_tick(st, next_i){
    console.log("UPDATE")
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.buildings =   nexts[next_i].buildings
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.heros =       nexts[next_i].heros
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.monsters =    nexts[next_i].monsters
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.treasure =    nexts[next_i].treasure
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.heros_left_to_spawn = nexts[next_i].heros_left_to_spawn
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.state = nexts[next_i].state
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.finished = nexts[next_i].finished
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    st.won = nexts[next_i].won
    console.log("BBBBBBBBBBBBBBBBBBBBB:",st.finished)
    return st
}
export function update_placeable_buildings(newData){
    placeable_buildings.length = 0;
    if (Array.isArray(newData)) {
        placeable_buildings.push(...newData);
    }
}