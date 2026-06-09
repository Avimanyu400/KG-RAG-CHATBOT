from neo4j import GraphDatabase

# --- DATA IMPORT ---
# In a real project, import these from your files instead of hardcoding
from disease_passages import DISEASE_PASSAGES, ADDITIONAL_TRIPLETS

def build_graph(uri, user, password):
    driver = GraphDatabase.driver(uri, auth=(user, password))
    
    # Extract triplets from passages
    all_triplets = []
    for passage in DISEASE_PASSAGES:
        all_triplets.extend(passage['triplets'])
    
    # Add external triplets
    all_triplets.extend(ADDITIONAL_TRIPLETS)

    # --- NEO4J TRANSACTION ---
    with driver.session() as session:
        # Using a single transaction to batch process all triplets
        query = """
        UNWIND $triplets AS row
        MERGE (s:DISEASE {name: row[0]})
        MERGE (t:DISEASE {name: row[2]})
        // Dynamically set relationship using APOC or direct creation
        // Note: For custom types, we use string formatting
        CALL apoc.create.relationship(s, replace(row[1], ' ', '_'), {}, t) YIELD rel
        RETURN count(rel) as total
        """
        result = session.run(query, triplets=all_triplets)
        print(f"Graph build complete. Processed {result.single()['total']} relationships.")
    
    driver.close()

# Update your credentials here
build_graph("bolt://100.54.41.10:7687", "neo4j", "pounds-photographs-stations")