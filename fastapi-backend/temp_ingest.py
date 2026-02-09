from rag.vector_store import setup_vector_store

if __name__ == "__main__":
    chunks_indexed = setup_vector_store("../docu-saurus/docs")
    print(f"Successfully indexed {chunks_indexed} chunks.")
