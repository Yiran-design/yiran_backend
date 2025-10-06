from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from typing import List
from utils import extract_text_from_pdf
from parser import parse_srr_fields

app = FastAPI()

@app.post("/upload")
async def upload_multiple_files(files: List[UploadFile] = File(...)):
    results = []

    for file in files:
        content = await file.read()
        text = extract_text_from_pdf(content)
        results.append({
            "filename": file.filename,
            "text": text
        })

    return JSONResponse(content={"files": results})