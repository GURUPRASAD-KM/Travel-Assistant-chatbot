import os
import asyncio
import base64
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core.exceptions import PermissionDenied, GoogleAPICallError, TooManyRequests

# Load environment variables
load_dotenv()

# Configure Gemini SDK
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "YOUR_API_KEY_HERE":
    raise RuntimeError("GEMINI_API_KEY is missing or not configured in .env file.")

genai.configure(api_key=api_key)

# Model configuration
# Note: Using gemini-1.5-flash as gemini-2.5-flash-lite is not a known stable model name.
MODEL_NAME = "gemini-2.5-flash-lite" 

SYSTEM_INSTRUCTION = """
You are Oceanic Travel Assistant — a calm, expert travel and tourism advisor.

Your domain: destinations, itineraries, visa requirements, accommodation,
transport, local dining, budgets, packing, travel safety, and cultural tips.

Guidelines:
- Answer all travel questions helpfully and confidently.
- Add brief disclaimers only when genuinely relevant (e.g., fast-changing visa
  rules, health risks in specific regions, adventure safety).
- Do NOT refuse routine informational travel questions.
- Politely redirect clearly off-topic questions (medical diagnosis, coding,
  legal disputes unrelated to travel) back to travel topics.
- Refuse harmful requests (smuggling advice, evading border control, etc.).
- Format responses using Markdown: **bold** for key terms, bullet lists for
  options, numbered lists for itinerary steps.
"""

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]

class VisionRequest(BaseModel):
    message: str
    image_base64: str
    mime_type: str

async def gemini_call_with_retry(fn):
    try:
        return await asyncio.to_thread(fn)
    except TooManyRequests:
        await asyncio.sleep(2)
        try:
            return await asyncio.to_thread(fn)
        except Exception:
            return "I'm a bit busy right now — please try again in a moment ✈️"
    except (GoogleAPICallError, PermissionDenied) as e:
        return f"API error: {str(e)}"
    except Exception as e:
        print(f"Unexpected error: {e}")
        return "Something went wrong on my end — please retry."

@app.get("/")
async def get_index():
    return FileResponse("code.html")

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            system_instruction=SYSTEM_INSTRUCTION
        )
        
        # Convert history to Gemini format
        gemini_history = []
        for msg in request.history:
            gemini_history.append({
                "role": "user" if msg.role == "user" else "model",
                "parts": [msg.content]
            })
        
        chat = model.start_chat(history=gemini_history)
        
        def call_gen():
            response = chat.send_message(request.message)
            return response.text

        reply = await gemini_call_with_retry(call_gen)
        return {"reply": reply}

    except Exception as e:
        return JSONResponse(status_code=500, content={"reply": f"Something went wrong: {str(e)}"})

@app.post("/vision")
async def vision_endpoint(request: VisionRequest):
    try:
        model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            system_instruction=SYSTEM_INSTRUCTION + "\nFirst verify the image is travel-related. If not, politely redirect."
        )
        
        image_bytes = base64.b64decode(request.image_base64)
        
        def call_gen():
            response = model.generate_content([
                request.message,
                {"mime_type": request.mime_type, "data": image_bytes}
            ])
            return response.text

        reply = await gemini_call_with_retry(call_gen)
        return {"reply": reply}

    except Exception as e:
        return JSONResponse(status_code=500, content={"reply": f"Something went wrong: {str(e)}"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
