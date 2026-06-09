import os
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Load environment variables from the .env file in the root directory
load_dotenv()

def get_graph_chain():
    # 1. Connect to your Neo4j DB instance using variables from .env
    graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD")
    )
    
    # 2. Initialize Gemini with a current, stable model
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
    
    # 3. Setup the GraphCypherQAChain
    # allow_dangerous_requests=True is used for development/educational purposes
    chain = GraphCypherQAChain.from_llm(
        llm, 
        graph=graph, 
        verbose=True, 
        allow_dangerous_requests=True
    )
    
    return chain