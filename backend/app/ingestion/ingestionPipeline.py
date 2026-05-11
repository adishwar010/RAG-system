from app.ingestion.pdf_parser import extractTextFromPDF
from app.ingestion.chunker import chunker
from app.services.embedding_service import generateEmbeddings
from app.vectorstore.chroma_client import storeEmbeddings
from app.ingestion.text_cleaner import cleanText




def processFile(contents, filename):
    extractedText = extractTextFromPDF(contents)
    cleanedText = cleanText(extractedText)
    chunkedData = chunker(cleanedText)
    embeddings = generateEmbeddings(chunkedData)

    metadatas = []
    for i,chunk in enumerate(chunkedData):
        metadatas.append(
            {
                'source': filename,
                'chunk_index': i
            }
        )

    storeEmbeddings(chunkedData,embeddings, metadatas)

    return{
        'embedding_dimension': len(embeddings[0]),
        'total_chunks': len(chunkedData)
    }

