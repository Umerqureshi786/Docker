from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import uvicorn

app = FastAPI(title="OpenAI Agent Service")

class AgentRequest(BaseModel):
    query: str

@app.get("/")
def health_check():
    return {"status": "running", "service": "OpenAI Agent API"}

@app.post("/agent/chat")
def chat_with_agent(request: AgentRequest):
    # In a real scenario, this would initialize the OpenAI Agent and process the query.
    # Since we might not have an API key in this demo environment, we'll mock the interaction 
    # if the key is missing, or attempt it if present.
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        return {
            "status": "success",
            "message": "Agent received your query (Mock Mode - No API Key set)",
            "original_query": request.query,
            "agent_response": "This is a simulated response because OPENAI_API_KEY is not set."
        }
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        # Simple chat completion as a proxy for an "agent" task
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": request.query}
            ]
        )
        return {
            "status": "success",
            "agent_response": completion.choices[0].message.content
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
