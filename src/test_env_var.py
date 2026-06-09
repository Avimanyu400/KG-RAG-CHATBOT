import os
from dotenv import load_dotenv

# This command reads the .env file and loads the variables into the environment
load_dotenv()

# Now you can access them using os.getenv()
neo4j_uri = os.getenv("NEO4J_URI")
api_key = os.getenv("GOOGLE_API_KEY")

print(f"Connected to: {neo4j_uri}")