import chromadb
from chromadb import PersistentClient

chromaPath = "./chromaDB"

# client = chromadb.Client()
client = chromadb.PersistentClient(path=chromaPath)

collection = client.get_or_create_collection(
    name='documents',
)

def storeEmbeddings(chunks, embeddings, metadatas):
    ids = []
    for index in range(len(chunks)):
        ids.append(str(index))
    
    collection.add(
        ids = ids,
        embeddings = embeddings.tolist(),
        documents = chunks,
        metadatas=metadatas
    )

def searchDocuments(queryEmbedding, topK = 3):
    results = collection.query(
        query_embeddings=queryEmbedding.tolist(),
        n_results= topK
    )
    # print(results['documents'])
    # print("metadata",results['metadatas'])
    return results
