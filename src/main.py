import gradio as gr
from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager
from graph_utils import get_graph_chain

import torch
from transformers import pipeline

# --- 1. Lifespan Management ---
qa_chain = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global qa_chain
    # Initialize the chain once when the server starts
    qa_chain = get_graph_chain()
    yield
    # Cleanup if needed
    qa_chain = None

# --- 2. Initialize FastAPI ---
app = FastAPI(title="GraphRAG API", lifespan=lifespan)

# --- 3. API Logic ---
class QueryRequest(BaseModel):
    question: str = Field(..., example="What are the treatments for Influenza?")

@app.post("/ask")
async def ask_question(request: QueryRequest = Body(...)):
    if qa_chain is None:
        raise HTTPException(status_code=500, detail="Chain not initialized")
    try:
        response = qa_chain.invoke({"query": request.question})
        return {"answer": response.get("result", "No answer found.")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- 4. Gradio UI Integration ---

def chat_fn(message, history):
    """Function to connect Gradio to your LangChain chain."""
    try:
        # Check if message is empty
        if not message:
            return "Please enter a valid medical question."
            
        response = qa_chain.invoke({"query": message})
        
        # Use .get() and provide a default fallback if 'result' is missing
        result = response.get("result")
        if not result:
            return "I couldn't find a direct answer for that in the medical database."
            
        return result
    except Exception as e:
        # Log the specific error for debugging
        print(f"Error in chat_fn: {e}")
        return "Sorry, I encountered an error while processing your request. Please try rephrasing your question."
    
# Create the Chat Interface
demo = gr.ChatInterface(
    fn=chat_fn,
    title="GraphRAG Medical Assistant- BITS Group 111",
    description="Ask questions about diseases, symptoms, and treatments.",
    examples=["What are the symptom of Asthma?", "What reduces blood pressure?", "What are the symptom of Heart failure?"],
)

# Mount Gradio to the FastAPI app at /ui
app = gr.mount_gradio_app(app, demo, path="/chat")

