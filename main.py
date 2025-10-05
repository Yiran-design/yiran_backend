from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from typing import List
from utils import parse_file
import pdfplumber
import io

app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "SRR 批量解析接口已启动"}

def extract_pdf_text(file_bytes: bytes) -> str:
    text = ""
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

@app.post("/process_batch")
async def process_batch(files: List[UploadFile] = File(...)):
    results = []



    for file in files:
        filename = file.filename.lower()
        content = await file.read()

        # 判断文件类型并提取文本
        if filename.endswith(".pdf"):
            text = extract_pdf_text(content)
        else:
            text = content.decode("utf-8", errors="ignore")

        # 调用统一解析函数
        parsed = parse_file(filename, text)

        results.append({
            "filename": filename,
            "data": parsed
        })

    return JSONResponse(content={"results": results})


