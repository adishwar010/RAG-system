from typing import List

from sentence_transformers import SentenceTransformer

# model = SentenceTransformer('all-MiniLM-L6-v2')
# model = SentenceTransformer('nomic-ai/nomic-embed-text-v1.5')
model = SentenceTransformer('BAAI/bge-m3')

def generateEmbeddings(chunks: List, model = model):
    embeddings = model.encode(chunks)

    return embeddings