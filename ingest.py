import os
import glob
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

load_dotenv()

qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

def ingest_knowledge_base():
    print("\n🚀 STARTING BATCH INGESTION TO QDRANT CLOUD")
    print("=" * 50)
    
    base_dir = "./knowledge_base"
    
    client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)
    
    # Switch to the ultra-cheap, highly efficient embedding model
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    for consultant_name in os.listdir(base_dir):
        folder_path = os.path.join(base_dir, consultant_name)
        
        if not os.path.isdir(folder_path):
            continue
            
        print(f"\n📂 Processing folder: {consultant_name}...")
        
        docs = []
        # Safely parse PDFs and Text files without triggering OpenCV
        for file_path in glob.glob(f"{folder_path}/**/*.*", recursive=True):
            try:
                if file_path.lower().endswith(".pdf"):
                    print(f"   -> Reading PDF: {os.path.basename(file_path)}")
                    loader = PyPDFLoader(file_path)
                    docs.extend(loader.load())
                elif file_path.lower().endswith(".txt"):
                    print(f"   -> Reading TXT: {os.path.basename(file_path)}")
                    loader = TextLoader(file_path, encoding='utf-8')
                    docs.extend(loader.load())
            except Exception as e:
                print(f"   -> ❌ Error reading {os.path.basename(file_path)}: {e}")
        
        if not docs:
            print(f"   -> ⚠️ No valid documents found. Skipping.")
            continue
            
        print(f"   -> Loaded {len(docs)} document pages/chunks. Splitting text...")
        splits = RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200
        ).split_documents(docs)
        
        collection_name = f"kb_{consultant_name}"
        if client.collection_exists(collection_name):
            client.delete_collection(collection_name=collection_name)
            
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
        )
        
        print(f"   -> Uploading {len(splits)} vector chunks to Qdrant Cloud...")
        QdrantVectorStore.from_documents(
            documents=splits,
            embedding=embeddings,
            url=qdrant_url,
            api_key=qdrant_api_key,
            collection_name=collection_name,
        )
        print(f"   -> ✅ Successfully ingested {consultant_name}.")

    print("\n" + "=" * 50)
    print("🎉 ALL KNOWLEDGE BASES INGESTED SUCCESSFULLY!")

if __name__ == "__main__":
    ingest_knowledge_base()