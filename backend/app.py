from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    # Save uploaded file to a temp location
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name
    try:
        loader = PyPDFLoader(tmp_path)
        documents = loader.load()
        full_text = " ".join([doc.page_content for doc in documents])
        print("Extracted Text:", full_text[:500])  # Print first 500 chars for debugging
        # # chapter_pattern = r"(Chapter\\s+\\d+.*)"
        # # chapters = re.findall(chapter_pattern, full_text)
        # # # For demo, just echo chapter titles and dummy summaries
        # # summaries = [f"Summary for {ch}" for ch in chapters]
        # return JSONResponse({"chapters": chapters, "summaries": summaries})
        return JSONResponse({"message": "PDF processed successfully", "text_preview": full_text[:500]})
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)
    finally:
        os.remove(tmp_path)
