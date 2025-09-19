from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from routes.hotel_routes import router as hotel_router
import aiohttp
import asyncio
import os
import json
from dotenv import load_dotenv
from services.openai_service import ask_openai
import base64

app = FastAPI(
    title="Hotel Chatbot API",
    description="Chatbot for Sunrise Hotel."
)
load_dotenv()
# ✅ Allow only your frontend URL
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Your React/Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routes
app.include_router(hotel_router, prefix="/api", tags=["Hotel Chatbot"])

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")  # Store securely in .env

async def text_to_speech(text: str) -> bytes:
    """
    Converts text to speech using Deepgram TTS.
    Returns audio bytes or empty bytes if an error occurs.
    """
    try:
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"Token {DEEPGRAM_API_KEY}",
                "Content-Type": "application/json",
            }
            # ✅ Specify the voice model in the URL query, not the JSON body
            tts_url = "https://api.deepgram.com/v1/speak?model=aura-asteria-en"

            payload = {"text": text}  # ✅ Only 'text' here

            async with session.post(tts_url, headers=headers, json=payload) as resp:
                if resp.status != 200:
                    error = await resp.text()
                    raise Exception(f"Deepgram error: {error}")
                return await resp.read()  # Raw audio bytes
    except Exception as e:
        print(f"❌ Deepgram TTS failed: {e}")
        return b""  # Return empty bytes on failure

# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     print("Client connected")

#     dg_url = "wss://api.deepgram.com/v1/listen?encoding=linear16&sample_rate=44100"

#     async with aiohttp.ClientSession() as session:
#         async with session.ws_connect(
#             dg_url,
#             headers={"Authorization": f"Token {DEEPGRAM_API_KEY}"}
#         ) as dg_ws:

#             async def receive_from_client():
#                 try:
#                     while True:
#                         audio_chunk = await websocket.receive_bytes()
#                         await dg_ws.send_bytes(audio_chunk)
#                 except Exception as e:
#                     print(f"Client disconnected: {e}")
#                     await dg_ws.close()

#             async def send_to_client():
#                 async for msg in dg_ws:
#                     if msg.type == aiohttp.WSMsgType.TEXT:
#                         print("Deepgram raw:", msg.data)  # <--- Add this
#                         data = json.loads(msg.data)
#                         if "channel" in data:
#                             alts = data["channel"].get("alternatives", [])
#                             if alts and alts[0].get("transcript"):
#                                 transcript = alts[0]["transcript"]
#                                 if transcript.strip():
#                                     print(transcript)
#                                     gpt_response =  ask_openai(transcript) if len(transcript) > 0 else transcript
#                                     await websocket.send_text(gpt_response)


#                     elif msg.type == aiohttp.WSMsgType.ERROR:
#                         print("Deepgram error:", msg)
#                         break
                    
#             await asyncio.gather(receive_from_client(), send_to_client())

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ Client connected")

    dg_url = "wss://api.deepgram.com/v1/listen?encoding=linear16&sample_rate=44100"

    async with aiohttp.ClientSession() as session:
        async with session.ws_connect(
            dg_url,
            headers={"Authorization": f"Token {DEEPGRAM_API_KEY}"}
        ) as dg_ws:

            async def receive_from_client():
                try:
                    while True:
                        audio_chunk = await websocket.receive_bytes()
                        await dg_ws.send_bytes(audio_chunk)
                except Exception as e:
                    print(f"❌ Client disconnected: {e}")
                    await dg_ws.close()

            async def send_to_client():
                async for msg in dg_ws:
                    if msg.type == aiohttp.WSMsgType.TEXT:
                        print("Deepgram raw:", msg.data)
                        data = json.loads(msg.data)
                        if "channel" in data:
                            alts = data["channel"].get("alternatives", [])
                            if alts and alts[0].get("transcript"):
                                transcript = alts[0]["transcript"]
                                if transcript.strip():
                                    print("📝 Transcript:", transcript)

                                    # ✅ Get GPT response
                                    gpt_response = ask_openai(transcript)
                                    print(gpt_response)

                                    # ✅ Convert GPT response to audio
                                    audio_bytes = await text_to_speech(gpt_response)
                                    if audio_bytes:
                                        # Convert to base64 for WebSocket transmission
                                        audio_b64 = base64.b64encode(audio_bytes).decode("utf-8")

                                        # Send as JSON so client can differentiate audio
                                        await websocket.send_text(json.dumps({
                                            "type": "audio",
                                            "text": gpt_response,
                                            "audio": audio_b64
                                        }))
                                    else:
                                        await websocket.send_text(json.dumps({
                                            "type": "error",
                                            "message": "Failed to generate audio"
                                        }))
                    elif msg.type == aiohttp.WSMsgType.ERROR:
                        print("❌ Deepgram error:", msg)
                        break

            await asyncio.gather(receive_from_client(), send_to_client())

@app.get("/")
def root():
    return {"message": "Welcome to Sunrise Hotel Chatbot API"}
