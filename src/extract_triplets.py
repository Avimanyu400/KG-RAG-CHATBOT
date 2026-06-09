import pandas as pd
from langchain_community.graphs import Neo4jGraph

# 1. Initialize the connection
graph = Neo4jGraph(
    url="bolt://100.54.41.10:7687", 
    username="neo4j", 
    password="pounds-photographs-stations"
)

    
def get_triplets_as_dataframe():
    # 2. Define the Cypher query
    # We retrieve the subject name, the relationship type, and the object name
    query = """
    MATCH (s)-[r]->(o)
    RETURN 
        s.name AS Subject, 
        type(r) AS Predicate, 
        o.name AS Object
    """
    
    # 3. Execute query and store results
    try:
        results = graph.query(query)
        
        # 4. Convert to Pandas DataFrame for easy viewing/exporting
        df = pd.DataFrame(results)
        return df
    except Exception as e:
        print(f"Error retrieving triplets: {e}")
        return None

# Execute and display
df_triplets = get_triplets_as_dataframe()

if df_triplets is not None:
    print(f"Successfully retrieved {len(df_triplets)} triplets.")
    print(df_triplets.head())
    
    # 5. Optional: Save to CSV for your project report
    df_triplets.to_csv(r"D:\BITS-KG\extracted_triplets.csv", index=False)
    print("Triplets saved to 'extracted_triplets.csv'")