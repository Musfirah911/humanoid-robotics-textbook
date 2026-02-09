
from .vector_store import search
from .vector_store import get_openai_client

def get_rag_response(question: str):
    """
    Retrieves relevant content from the vector store and generates a response.
    """
    if not question.strip():
        return "Ask me anything related to Physical AI & Humanoid Robotics."

    search_results = search(question)

    if not search_results:
        return "I can only answer questions related to this book."

    context = ""
    source = ""
    for result in search_results:
        context += result.payload["text"] + "\n\n"
        source = f"Chapter X – {result.payload['title']}" # Placeholder for chapter

    openai_client = get_openai_client()

    completion = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant for the book 'Physical AI & Humanoid Robotics'. Answer the user's question based on the provided context. If the context is not relevant, say that you can only answer questions about the book."},
            {"role": "user", "content": f"Question: {question}\n\nContext: {context}"}
        ],
        temperature=0.0,
        timeout=30.0,
    )

    answer = completion.choices[0].message.content
    
    return f"{answer}\n\nSource: {source}"
