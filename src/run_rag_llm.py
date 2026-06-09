from graph_utils import get_graph_chain

def main():
    # Initialize the chain
    qa_chain = get_graph_chain()
    
    # Ask a question
    user_query = "What are the symptom of Asthma?"
    
    try:
        response = qa_chain.invoke({"query": user_query})
        print("\n--- Answer ---")
        print(response["result"])
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()