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

    let state_copy =  structuredClone(state)

    if (nexts.length != 0){
        state_copy = update_with_tick(state_copy,nexts[nexts.length-1])
    }

    const reponse = await fetch("http://127.0.0.1:8000/game-update",{
        method: 'POST',
        headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(state_copy)
    })


    if (!reponse.ok){
        throw new Error(`Response status: ${response.status}`);
    }
    const res = await reponse.json()
    next_nexts.splice(0,next_nexts.length,...res.changes)
}

function switch_nexts(){
    nexts.splice(0,nexts.length,...next_nexts)
}

export async function advence_state(){

    console.log("HIIII")

    if (HasChanged){
        nexts.length = 0
        await add_to_nexts()
        switch_nexts()
        HasChanged = false
    }

    if (state.finished === true){
        return
    }
    if (nextTick === (nexts.length - 10)){
        add_to_nexts()
    }

    if (nextTick == nexts.length){

        if (next_nexts.length == 0){
            await add_to_nexts()
        }
        switch_nexts()
        nextTick = 0
    }
    if (nexts.length === 0){
        throw new Error(`Response status: ${response.status}`);
    }
    update_with_tick(state,nextTick)
}

export function update_with_tick(st,next_i){
    st.buildings =   nexts[next_i].buildings
    st.heros =       nexts[next_i].heros
    st.monsters =    nexts[next_i].monsters
    st.treasure =    nexts[next_i].treasure
    st.heros_left_to_spawn = nexts[next_i].heros_left_to_spawn
    st.state = nexts[next_i].state
    st.finished = nexts[next_i].finished
    st.won = nexts[next_i].won
    return st
}
export function update_placeable_buildings(newData){
    placeable_buildings.length = 0;
    if (Array.isArray(newData)) {
        placeable_buildings.push(...newData);
    }
}