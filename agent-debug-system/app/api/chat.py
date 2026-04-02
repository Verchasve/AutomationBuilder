from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import json
import asyncio
from app.core.agent.multi_orchestrator import MultiOrchestrator

router = APIRouter()

@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            prompt = payload.get("prompt", "")
            
            await websocket.send_text(json.dumps({
                "type": "status",
                "message": f"Organizing pipeline for: '{prompt[:30]}...'"
            }))
            
            orchestrator = MultiOrchestrator(websocket)
            await orchestrator.run_pipeline(prompt)

    except WebSocketDisconnect:
        print("WebSocket client disconnected")
