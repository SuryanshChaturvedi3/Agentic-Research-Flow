from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agent_logic.llm_chain import build_agent_graph

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

agent_app = build_agent_graph()

class ResearchRequest(BaseModel):
    topic: str

@app.post("/api/research-and-draft")
async def generate_research_email(request: ResearchRequest):
    try:
        initial_state = {"topic": request.topic}
        final_state = agent_app.invoke(initial_state) # type: ignore
        generated_email = final_state.get("final_email")
        
        if not generated_email:
            raise HTTPException(status_code=500, detail="Generation failed")
            
        return {
            "status": "success",
            "topic": request.topic,
            "data": generated_email
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def read_root():
    return {"status": "active"}