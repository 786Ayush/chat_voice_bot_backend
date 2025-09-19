from fastapi import APIRouter
from pydantic import BaseModel
from controllers.hotel_controller import handle_user_input

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat_with_bot(request: ChatRequest):
    """Chatbot endpoint."""
    reply = handle_user_input(request.message)
    return {"reply": reply}
