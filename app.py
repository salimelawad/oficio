from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import io

app = FastAPI()


class DocumentRequest(BaseModel):
    content: str
    lawyer_name: str
    inpreabogado: str
    title: str
    city: str
    date: str
    show_line_numbers: bool = False
    show_page_numbers: bool = True


@app.post("/generate")
def generate(req: DocumentRequest):
    from pdf_generator import generate_pdf
    pdf = generate_pdf(req)
    return StreamingResponse(
        io.BytesIO(pdf),
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=documento_legal.pdf"},
    )


PUBLIC_DIR = Path(__file__).resolve().parent / "public"
if PUBLIC_DIR.is_dir():
    app.mount("/", StaticFiles(directory=PUBLIC_DIR, html=True), name="public")
