
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# Import existing RAG functions
from ingestion import generate_output, rag_retriever, llm


app = FastAPI(
    title="U Finn Salon RAG Chatbot",
    description="PDF-based AI chatbot for U Finn Unisex Salon",
    version="1.0.0"
)


# Frontend permissions
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
        "http://127.0.0.1:5173",
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://ufinn-salon.vercel.app"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


# Request format
class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )


# Response format
class ChatResponse(BaseModel):
    answer: str
    success: bool = True


# Homepage
@app.get("/")
def home():
    return {
        "success": True,
        "message": "U Finn Salon Chatbot API is running!"
    }


# Health check
@app.get("/health")
def health():
    return {
        "success": True,
        "status": "healthy"
    }


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    user_message = request.message.strip()

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Please enter a question."
        )

    try:
        # Send the question to your RAG pipeline
        answer = generate_output(
            user_message,
            rag_retriever,
            llm
        )

        if not answer or not str(answer).strip():
            answer = (
                "Sorry, I couldn't find an answer. "
                "Please contact U Finn Salon directly."
            )

        return ChatResponse(
            answer=str(answer),
            success=True
        )

    except Exception as error:
        print("CHATBOT ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer right now."
        )
