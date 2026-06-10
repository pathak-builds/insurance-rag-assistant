import ollama

from utils.vector_store import load_vector_store
from utils.embeddings import create_embeddings

MODEL_NAME = "mistral"

def retrieve_context(question: str, top_k: int = 3):
    
    index, chunks = load_vector_store()
    
    query_embedding = create_embeddings([question])
    
    distance, indices = index.search(
        query_embedding,
        top_k
    )
    
    retrieved_chunks = []
    
    for idx in indices[0]:
        if (idx < len(chunks)):
            retrieved_chunks.append(chunks[idx])
            
    return retrieved_chunks

def generate_answer(question: str):
    
    context_chunks = retrieve_context(question)
    
    if not context_chunks: 
        return " No relevant information found in the documents."
    
    context = "\n\n".join(context_chunks)
    
    prompt = f"""
You are an insurance document assistant.
Answer only using the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response["message"]["content"]

        return answer, context

    except Exception as e:
        raise Exception(
            f"Ollama error: {e}"
        )
            
        
    
    
    
    
    
   
    
   