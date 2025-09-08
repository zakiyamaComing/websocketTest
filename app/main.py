from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    )

class Item(BaseModel):
    valueStr: str = Field(..., min_length=1)


@app.post("/")
async def root(item:Item):
    print(item)
    return {"message": item.valueStr}


@app.websocket("/websocket")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        print(f"受信：{data}")
        await websocket.send_text(f"サーバーから：{data}")