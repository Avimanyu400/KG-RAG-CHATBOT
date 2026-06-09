import os
from langchain_neo4j import Neo4jGraph
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_graph_chain():
    # 1. Connect to your Neo4j DB
    graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD")
    )
    
    # 2. Initialize the local GPT-2 pipeline
    # We use 'text-generation' for GPT-2
    local_pipeline = pipeline(
        "text-generation", 
        model="gpt2", 
        max_new_tokens=100, 
        do_sample=True, 
        temperature=0.7
    )
    
    # Wrap it for LangChain
    llm = HuggingFacePipeline(pipeline=local_pipeline)
    
    # 3. Setup the GraphCypherQAChain
    chain = GraphCypherQAChain.from_llm(
        llm, 
        graph=graph, 
        verbose=True, 
        allow_dangerous_requests=True
    )
    
    return chain