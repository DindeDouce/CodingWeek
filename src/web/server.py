from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import json

app = FastAPI()

# Mount static folder for JS and sprites
app.mount("/static", StaticFiles(directory="static"), name="static")

# Game grid size
GRID_WIDTH = 10
GRID_HEIGHT = 10

# Initial player position
player = {"x": 0, "y": 0}

html = """
<!DOCTYPE html>
<html>
  <body>
    <h2>FastAPI Canvas Game</h2>
    <canvas id="gameCanvas" width="320" height="320" style="border:1px solid black;"></canvas>
    <script src="/static/game.js"></script>
  </body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def get():
    return html

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        # Send initial player position
        await websocket.send_json({"player": player})
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            action = msg.get("action")

            # Update player position based on arrow keys
            if action == "move":
                dx = msg.get("dx", 0)
                dy = msg.get("dy", 0)
                new_x = max(0, min(GRID_WIDTH - 1, player["x"] + dx))
                new_y = max(0, min(GRID_HEIGHT - 1, player["y"] + dy))
                player["x"] = new_x
                player["y"] = new_y

                # Send updated position back
                await websocket.send_json({"player": player})
    except WebSocketDisconnect:
        print("Client disconnected")
        