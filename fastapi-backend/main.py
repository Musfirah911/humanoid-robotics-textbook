from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from rag.rag_pipeline import get_rag_response

class ChatRequest(BaseModel):
    question: str

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(req: ChatRequest):
    answer = get_rag_response(req.question)
    return {
        "answer": answer
    }


@app.get("/")
async def read_root():
    return {"message": "Welcome to the Humanoid Robotics Textbook FastAPI Backend!"}