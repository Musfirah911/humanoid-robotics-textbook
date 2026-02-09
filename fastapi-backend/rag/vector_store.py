
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
from openai import OpenAI
from .ingestion import get_book_content

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

COLLECTION_NAME = "humanoid_robotics_textbook"

def get_qdrant_client():
    """Initializes and returns a Qdrant client."""
    if QDRANT_URL and QDRANT_URL != "your_qdrant_url_here":
        if QDRANT_API_KEY:
            client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
            print(f"Returning remote Qdrant client with URL: {QDRANT_URL}")
            return client
        client = QdrantClient(url=QDRANT_URL)
        print(f"Returning remote Qdrant client with URL: {QDRANT_URL}")
        return client
    client = QdrantClient(":memory:")
    print("Returning in-memory Qdrant client")
    return client

def get_openai_client():
    """Initializes and returns an OpenAI client."""
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is not set in the environment variables.")
    return OpenAI(api_key=OPENAI_API_KEY)

def embed_text(text, client):
    """Embeds text using OpenAI's API."""
    response = client.embeddings.create(input=text, model="text-embedding-ada-002")
    return response.data[0].embedding

def setup_vector_store(docs_path: str):
    """
    Sets up the Qdrant vector store, ingests the book content,
    and upserts the embeddings into the collection.
    """
    qdrant_client = get_qdrant_client()
    openai_client = get_openai_client()

    # Create collection if it doesn't exist
    try:
        qdrant_client.get_collection(collection_name=COLLECTION_NAME)
    except Exception:
        qdrant_client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),
        )

    chunks = get_book_content(docs_path)
    
    points = []
    for chunk in chunks:
        embedding = embed_text(chunk["text"], openai_client)
        points.append(models.PointStruct(
            id=chunk["id"],
            vector=embedding,
            payload=chunk["metadata"]
        ))
        
    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )
    
    return len(chunks)

def search(query: str):
    """
    Searches the vector store for the most relevant chunks.
    """
    qdrant_client = get_qdrant_client()
    openai_client = get_openai_client()
    
    embedded_query = embed_text(query, openai_client)
    
    search_result = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=embedded_query,
        limit=3
    )
    
    return search_result
