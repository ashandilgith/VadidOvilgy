import os
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from schemas import AgentState 
from dotenv import load_dotenv

load_dotenv()

qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

def framework_retriever(state: AgentState):
    print("\n--- SPOKE: KNOWLEDGE RETRIEVAL ---")
    
    # We prefix with "kb_" to match what our ingest script created
    collection_name = f"kb_{state['selected_strategist']}"
    
    # Connect to the Qdrant Cloud client
    client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)
    
    # Check if this consultant's collection actually exists in the cloud
    if not client.collection_exists(collection_name):
        print(f"   -> ⚠️ No cloud database found for {collection_name}. Relying on general knowledge.")
        return {"strategist_context": "General GTM best practices apply. No specific framework found."}

    print(f"   -> Querying Qdrant Cloud collection: {collection_name}...")
    
    # Initialize a read-only connection to the existing vector store

    # Initialize a read-only connection to the existing vector store
    qdrant = QdrantVectorStore(
        client=client,
        collection_name=collection_name,
        embedding=OpenAIEmbeddings(model="text-embedding-3-small"), # <-- Add the model here
    )
    
    retriever = qdrant.as_retriever(search_kwargs={"k": 3})
    
    # We use the product description to hunt for the most relevant framework rules
    query = f"Positioning and strategic rules for: {state['product_description']}"
    retrieved_docs = retriever.invoke(query)
    
    context = "\n\n".join([d.page_content for d in retrieved_docs])
    print(f"   -> ✅ Successfully retrieved context from {collection_name}.")
    
    return {"strategist_context": context}