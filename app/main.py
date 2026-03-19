from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.core.extractor import extract_document
from app.api.schemas import ExtractionRequest, ExtractionResponse
import uvicorn

app = FastAPI(title="DocIntel API", description="Document intelligence — structured JSON with confidence scores.", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def root():
    return {"status": "online", "service": "DocIntel API", "domains": ["medical", "legal", "financial"]}

@app.post("/extract/{domain}", response_model=ExtractionResponse)
async def extract(domain: str, request: ExtractionRequest):
    if domain not in ["medical", "legal", "financial"]:
        raise HTTPException(status_code=400, detail="Domain must be: medical, legal, or financial")
    result = await extract_document(domain, request.document_text)
    return result

@app.get("/domains")
def list_domains():
    return {"medical": "Discharge summaries, lab reports", "legal": "Contracts, agreements", "financial": "Earnings reports, filings"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8002, reload=True)
