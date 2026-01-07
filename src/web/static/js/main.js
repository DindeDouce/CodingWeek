import { sendUpdate } from './network.js';

console.log("Game Client Started");

// 1. Init
sendUpdate({ action: "INIT" });

// Loop
setInterval(() => {
    sendUpdate({ action: "TICK" });
}, 1000);


window.addEventListener("keydown", (e) => {
    if(e.key === "ArrowUp") sendUpdate({ action: "MOVE", dir: "UP" });
    // etc...
});