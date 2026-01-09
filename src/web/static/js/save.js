import { draw, loadAssets, loadMapList } from './render.js';
import { startGame } from './network.js';
import { initInput } from './input.js'; // <--- 1. Import this
import { state, advence_state, setHasChanged, updateGlobalState } from './state.js';


export const inputFile = document.getElementById("LoadButton");

export function loadstate(json_txt){
    json_json = JSON.parse(json_txt)
    updateGlobalState(json_json)
}



export function save_state(){
    const state_txt = JSON.stringify(state)
    const dllink = document.createElement('a')
    const blb = new Blob([state_txt],{type:'test/plain'})
    const fileURL = URL.createObjectURL(blb)
    dllink.href = fileURL
    dllink.download = 'save.json'
    document.body.appendChild(dllink)
    dllink.click()
    URL.revokeObjectURL(fileURL)
}
