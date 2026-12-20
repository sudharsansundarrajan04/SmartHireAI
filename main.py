from matcher import calculate_match
from pydantic import BaseModel

from fastapi import FastAPI, UploadFile, File, HTTPException
import fitz

app = FastAPI(title="SmartHire AI Resume API")

@app.get("/")
def home():
    return {"message": "SmartHire AI API is running"}

@app.post("/extract-resume")
async def extract_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file"
        )

    try:
        pdf_bytes = await file.read()
        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        text = ""

        for page in document:
            text += page.get_text() + "\n"

        document.close()

        return {
            "filename": file.filename,
            "total_pages": len(fitz.open(
                stream=pdf_bytes,
                filetype="pdf"
            )),
            "extracted_text": text
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read this PDF"
        )
class MatchRequest(BaseModel):
    candidate_skills: list[str]
    required_skills: list[str]


@app.post("/match-candidate")
def match_candidate(request: MatchRequest):

    result = calculate_match(
        request.candidate_skills,
        request.required_skills
    )

    return result