from pypdf import PdfReader
from io import BytesIO

def extractTextFromPDF( pdfBytes: bytes) -> str:
    pdfStream = BytesIO(pdfBytes)
    reader = PdfReader(pdfStream)
    txt = ""
    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            txt += extracted + "\n"
    
    return txt