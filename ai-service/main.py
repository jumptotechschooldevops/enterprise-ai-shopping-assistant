from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from anthropic import Anthropic
from app.rag.retrieve import retrieve
import os

load_dotenv()

app = FastAPI()

# -----------------------------
# Enable CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "FreshMart AI Service Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/chat")
async def chat(request: ChatRequest):

    # Retrieve relevant documents from Qdrant
    context = retrieve(request.question)

    prompt = f"""
You are FreshMart's AI Shopping Assistant.

Answer ONLY using the information below.

If the answer is not contained in the context,
say:

'I don't have that information.'

=========================
CONTEXT

{context}

=========================

QUESTION

{request.question}
"""

    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=300,
        system="You are a helpful shopping assistant.",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "answer": response.content[0].text
    }
