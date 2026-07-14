import os

from anthropic import Anthropic
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.rag.retrieve import retrieve

load_dotenv()

app = FastAPI(title="FreshMart AI Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

if not anthropic_api_key:
    raise RuntimeError(
        "ANTHROPIC_API_KEY environment variable is missing."
    )

client = Anthropic(api_key=anthropic_api_key)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "FreshMart AI Service Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        context = retrieve(request.question)

        if not context:
            return {
                "answer": "I don't have that information."
            }

        prompt = f"""
You are FreshMart's AI Shopping Assistant.

Answer only from the supplied FreshMart context.

If the answer is not available in the context, respond:
"I don't have that information."

CONTEXT:
{context}

CUSTOMER QUESTION:
{request.question}
"""

        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=300,
            system="You are a helpful FreshMart shopping assistant.",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return {
            "answer": response.content[0].text
        }

    except Exception as error:
        print(
            "Chat request failed:",
            type(error).__name__,
            str(error),
            flush=True,
        )

        raise HTTPException(
            status_code=500,
            detail="AI request failed.",
        ) from error
