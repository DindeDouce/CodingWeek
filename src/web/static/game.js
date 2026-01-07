const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");
const tileSize = 32;

// Load player sprite
const playerImg = new Image();
playerImg.src = "../../assets/duuude.png";

let player = {x: 0, y: 0};

// Connect to server
const ws = new WebSocket("ws://localhost:8000/ws");

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  player = data.player;
  draw();
};

// Draw the grid and player
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // Draw empty tiles
  for (let y = 0; y < 10; y++) {
    for (let x = 0; x < 10; x++) {
      ctx.fillStyle = "lightgray";
      ctx.fillRect(x*tileSize, y*tileSize, tileSize, tileSize);
      ctx.strokeRect(x*tileSize, y*tileSize, tileSize, tileSize);
    }
  }

  // Draw player sprite
  ctx.drawImage(playerImg, player.x*tileSize, player.y*tileSize, tileSize, tileSize);
}

// Handle arrow key input
document.addEventListener("keydown", (e) => {
  let dx = 0, dy = 0;
  if (e.key === "ArrowUp") dy = -1;
  if (e.key === "ArrowDown") dy = 1;
  if (e.key === "ArrowLeft") dx = -1;
  if (e.key === "ArrowRight") dx = 1;

  if (dx !== 0 || dy !== 0) {
    ws.send(JSON.stringify({action: "move", dx, dy}));
  }
});
