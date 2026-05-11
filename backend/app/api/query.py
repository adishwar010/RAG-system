from fastapi import APIRouter
from app.services.embedding_service import generateEmbeddings
from app.vectorstore.chroma_client import searchDocuments
from app.services.llm_service import generate_response

router = APIRouter()

@router.get('/query')
async def queryRag(question: str):
    queryEmbedding = generateEmbeddings(question)
    retrieve = searchDocuments(queryEmbedding)
    documents = retrieve['documents'][0]
    context = '\n\n'.join(documents)
    answer = generate_response(context, question)
    # print(answer)
    return{
        'question':question,
        'answer': answer,
        'retrieved_chunks': documents
    }