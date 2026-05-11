from fastapi import UploadFile, File, APIRouter
from app.ingestion.ingestionPipeline import processFile

router = APIRouter()

@router.post('/upload')
async def upload_pdf( file: UploadFile = File(...)):
    
    contents = await file.read()

    results = processFile(contents, file.filename)

    return{
        'message': 'File uploaded',
        'filename': file.filename,
        'embedding_dimension': results['embedding_dimension'],
        'total_chunks': results['total_chunks']
    }