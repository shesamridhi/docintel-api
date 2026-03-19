from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from app.core.config import settings
from app.core.prompts import DOMAIN_PROMPTS
import json, time

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, openai_api_key=settings.OPENAI_API_KEY, model_kwargs={"response_format": {"type": "json_object"}})

async def extract_document(domain, text):
    start = time.time()
    try:
        response = llm.invoke([
            SystemMessage(content=DOMAIN_PROMPTS[domain]),
            HumanMessage(content=f"Extract from this {domain} document:\n\n{text}")
        ])
        extracted = json.loads(response.content)
        warnings = _validate(extracted, domain)
        return {
            "domain": domain,
            "extracted_data": extracted,
            "overall_confidence": extracted.get("overall_confidence", 0.85),
            "completeness": extracted.get("completeness", "complete"),
            "warnings": warnings,
            "processing_time_seconds": round(time.time() - start, 2)
        }
    except Exception as e:
        return {"domain": domain, "extracted_data": {}, "overall_confidence": 0.0, "completeness": "poor", "warnings": [str(e)], "processing_time_seconds": round(time.time() - start, 2)}

def _validate(data, domain):
    warnings = []
    required = {"medical": ["patient","diagnoses","medications"], "legal": ["parties","financial_terms"], "financial": ["revenue_metrics","profitability"]}
    for f in required.get(domain, []):
        if not data.get(f):
            warnings.append(f"Field '{f}' missing — check document quality.")
    return warnings
