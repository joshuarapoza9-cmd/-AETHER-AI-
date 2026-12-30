
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="AETHER AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: list = []

@app.get("/")
def home():
    return {"app": "AETHER AI", "status": "online"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="AI service is not configured yet."
        )

    try:
        client = OpenAI(api_key=api_key)

        messages = [
            {
                "role": "system",
                "content": (
                    "You are AETHER AI, an intelligent and helpful AI "
                    "assistant. Help users plan, create, research, and "
                    "solve problems. Never claim to have performed an "
                    "action unless it was actually completed. Ask for "
                    "user approval before consequential actions."
                )
            }
        ]

        messages.extend(request.history[-20:])
        messages.append({
            "role": "user",
            "content": request.message
        })

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        return {
            "reply": response.choices[0].message.content
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"AI request failed: {str(error)}"
        )
