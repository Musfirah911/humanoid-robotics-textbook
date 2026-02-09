import os
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from qdrant_client import QdrantClient
import glob

# --- Configuration ---
QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")
QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY", "")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
COLLECTION_NAME = "humanoid_robotics_textbook"
MARKDOWN_PATH = "docu-saurus/docs/**/*.md"

# --- Initialize Clients and Models ---
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
llm = ChatOpenAI(api_key=OPENAI_API_KEY, model="gpt-3.5-turbo")

def load_and_chunk_documents():
    """Loads markdown files, splits them into chunks, and stores them in Qdrant."""
    print("Loading and chunking documents...")
    paths = glob.glob(MARKDOWN_PATH)
    documents = []
    for path in paths:
        loader = UnstructuredMarkdownLoader(path)
        documents.extend(loader.load())

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunked_documents = text_splitter.split_documents(documents)

    print(f"Loaded {len(documents)} documents and split them into {len(chunked_documents)} chunks.")

    Qdrant.from_documents(
        chunked_documents,
        embeddings,
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        collection_name=COLLECTION_NAME,
        force_recreate=True,
    )
    print("Documents stored in Qdrant.")

def get_rag_response(query: str):
    """
    Retrieves relevant documents from Qdrant and generates a response using an LLM.
    """
    vectorstore = Qdrant(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        embeddings=embeddings,
    )
    retriever = vectorstore.as_retriever()

    template = """Answer the question based only on the following context:
    {context}

    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)

    retrieval_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return retrieval_chain.invoke(query)

if __name__ == "__main__":
    # This allows running the script directly to populate the database
    # Make sure to set the environment variables QDRANT_URL, QDRANT_API_KEY, and OPENAI_API_KEY
    if not QDRANT_URL or not QDRANT_API_KEY or not OPENAI_API_KEY:
        print("Please set the QDRANT_URL, QDRANT_API_KEY, and OPENAI_API_KEY environment variables.")
    else:
        load_and_chunk_documents()
        print("\n--- Testing RAG response ---")
        test_query = "What is ROS2?"
        response = get_rag_response(test_query)
        print(f"Query: {test_query}")
        print(f"Response: {response}")