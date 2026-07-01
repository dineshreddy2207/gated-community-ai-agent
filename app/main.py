from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import build_agent

app = FastAPI(
    title="Gated Community Leasing Assistant",
    description="A conversational assistant for a gated residential community, capable of answering questions about apartment availability, pricing, amenities, and community policies.",
    version="1.0.0",
)

agent = build_agent()


class ChatRequest(BaseModel):
    session_id: str
    message: str


class ChatResponse(BaseModel):
    session_id: str
    reply: str


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    config = {"configurable": {"thread_id": req.session_id}}

    result = agent.invoke(
        {"messages": [{"role": "user", "content": req.message}]},
        config=config,
    )

    # The last message in the returned list is the agent's final reply
    reply_text = result["messages"][-1].content

    return ChatResponse(session_id=req.session_id, reply=reply_text)


@app.delete("/chat/{session_id}")
def reset_session(session_id: str):
    return {"status": "note", "detail": "Start a new session_id to reset history."}


@app.get("/health")
def health():
    return {"status": "ok"}