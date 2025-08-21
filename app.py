from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain.chat_models import ChatOpenAI
from langchain.agents import load_tools, initialize_agent, AgentType
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins. Replace "*" with specific origins if needed.
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# Initialize LangChain components
llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
tools = load_tools(["llm-math", "wikipedia"], llm=llm)
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    handle_parsing_errors=True,
    verbose=True,
)

# Request model for the /ask endpoint
class QuestionRequest(BaseModel):
    question: str

# Store the last response
last_response = None

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    global last_response
    question = request.question
    if not question:
        raise HTTPException(status_code=400, detail="No question provided")
    try:
        # Get the full response from the agent
        full_response = agent(question)
        print(f"Full response from agent: {full_response}")  # Log the full response

        # Extract the "output" field from the response
        if isinstance(full_response, dict) and "output" in full_response:
            final_answer = full_response["output"]
        else:
            final_answer = "Could not extract a final answer."

        last_response = final_answer  # Store the final answer
        return {"message": "Question received"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/response")
async def get_response():
    if last_response is None:
        raise HTTPException(status_code=400, detail="No response available")
    return {"response": last_response}