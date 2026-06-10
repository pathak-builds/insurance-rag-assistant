import os
import faiss
import pickle
import numpy as np

INDEX_DIR = "vector_store/faiss_index"

INDEX_FILE = os.path.join(INDEX_DIR, "insurance.index")
CHUNKS_FILE = os.path.join(INDEX_DIR, "chunks.pkl")

def save_vector_store(embeddings, chunks):
    
    os.makedirs(INDEX_DIR, exist_ok=True)
    
    dimension = embeddings.shape[1]
    
    index = faiss.IndexFlatL2(dimension)
    
    index.add(np.array(embeddings))
    
    faiss.write_index(index, INDEX_FILE)
    
    with open(CHUNKS_FILE, "wb") as f:
        pickle.dump(chunks, f)
        
def load_vector_store():
    
    if not os.path.exists(INDEX_FILE):
        raise FileNotFoundError("FAISS index file not found.")
    
    index = faiss.read_index(INDEX_FILE)
    
    with open(CHUNKS_FILE, "rb") as f:
        chunks = pickle.load(f)
        
    return index, chunks

