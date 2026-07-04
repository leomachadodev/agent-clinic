from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import PlainTextResponse

router = APIRouter()

VERIFY_TOKEN = "clinic-agent-123"


@router.get("/webhook", response_class=PlainTextResponse)
async def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge

    raise HTTPException(status_code=403, detail="Token inválido")


@router.post("/webhook")
async def receive_message(request: Request):

    body = await request.json()

    print("\n===== WEBHOOK RECEBIDO =====")
    print(body)
    print("============================\n")

    return {"status": "received"}