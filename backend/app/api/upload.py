from fastapi import UploadFile, File, APIRouter
from app.ingestion.pdf_parser import extractTextFromPDF
from app.ingestion.chunker import chunker
from app.services.embedding_service import generateEmbeddings
from app.vectorstore.chroma_client import storeEmbeddings

router = APIRouter()

@router.post('/upload')
async def upload_pdf( file: UploadFile = File(...)):
    contents = await file.read()
    extractedText = extractTextFromPDF(contents)
    chunkedData = chunker(extractedText)
    embeddings = generateEmbeddings(chunkedData)
    storeEmbeddings(chunkedData,embeddings)

    # print(embeddings)

    return{
        'message': 'File uploaded',
        'filename': file.filename,
        'embedding_dimension': len(embeddings[0]),
        'total_chunks': len(chunkedData)
    }