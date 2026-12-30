
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from ddgs import DDGS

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

def search_web(query):
    try:
        results = DDGS().text(query, max_results=5)
        items = []
        for result in results:
            items.append(
                f"Title: {result.get('title', '')}\n"
                f"URL: {result.get('href', '')}\n"
                f"Summary: {result.get('body', '')}"
            )
        return "\n\n".join(items) or "No results found."
    except Exception as error:
        return f"Search unavailable: {type(error).__name__}"

@app.get("/")
def home():
    return {"app": "AETHER AI", "status": "online"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: ChatRequest):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(503, "Groq API key is not configured.")

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

        messages = [{
            "role": "system",
            "content": (
                "You are AETHER AI, a helpful intelligent assistant. "
                "Help users plan, research, create, and solve problems. "
                "Use supplied web search results for current information. "
                "Include source URLs when available. Never invent sources. "
                "Be honest when a search fails. Ask approval before "
                "consequential actions."
            )
        }]

        messages.extend(request.history[-20:])

        keywords = [
            "search", "latest", "today", "current",
            "news", "right now", "look up", "online",
            "this week", "price", "recent"
        ]

        if any(word in request.message.lower() for word in keywords):
            results = search_web(request.message)
            messages.append({
                "role": "system",
                "content": "Live web search results:\n" + results
            })

        messages.append({
            "role": "user",
            "content": request.message
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages
        )

        return {"reply": response.choices[0].message.content}

    except Exception as error:
        raise HTTPException(
            500,
            detail=f"AI request failed: {type(error).__name__}"
        )
