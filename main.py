# main.py
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import logging
from contextlib import asynccontextmanager

from crewai import Crew, Process
from agents import financial_analyst
from task import analyze_financial_document

# ---------------------------
# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("financial-analyzer")

# ---------------------------
# Lifespan to print startup info in terminal
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("=== Financial Document Analyzer ===")
    print("Swagger UI: http://127.0.0.1:8000/docs")
    print("ReDoc UI:   http://127.0.0.1:8000/redoc")
    yield
    print("Shutting down Financial Document Analyzer")

# ---------------------------
# FastAPI app
app = FastAPI(
    title="Financial Document Analyzer",
    description="Upload financial documents (PDF) and analyze them using CrewAI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# ---------------------------
# Hybrid run_crew function with structured mock
def run_crew(query: str, file_path: str):
    openai_key = os.environ.get("OPENAI_API_KEY")

    if not openai_key:
        logger.warning("No OPENAI_API_KEY found. Using mock analysis.")
        # Structured mock output
        return {
            "summary": f"Mock analysis for '{file_path}'",
            "financials": {
                "revenue": "$1.2B",
                "profit": "$200M",
                "debt": "$500M",
                "growth": "8% YoY"
            },
            "strengths": ["Strong revenue growth", "Solid cash reserves"],
            "weaknesses": ["High debt ratio", "Dependence on single product line"],
            "investment_insights": "Company is moderately safe for investment with potential growth"
        }

    try:
        financial_crew = Crew(
            agents=[financial_analyst],
            tasks=[analyze_financial_document],
            process=Process.sequential,
        )

        result = financial_crew.kickoff({
            "query": query,
            "file_path": file_path,
        })
        return result

    except Exception as e:
        logger.error(f"Error during CrewAI processing: {e}")
        # Fallback to structured mock
        return {
            "summary": f"Mock analysis (fallback) for '{file_path}' due to error: {e}",
            "financials": {
                "revenue": "$0",
                "profit": "$0",
                "debt": "$0",
                "growth": "0%"
            },
            "strengths": [],
            "weaknesses": [],
            "investment_insights": "No real data available"
        }

# ---------------------------
# Root endpoint
@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}

# ---------------------------
# Analyze endpoint
@app.post("/analyze")
async def analyze_document_api(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
):
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)

        # Save uploaded PDF
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Run hybrid analysis
        response = run_crew(query=query.strip(), file_path=file_path)

        return {
            "status": "success",
            "query": query,
            "analysis": response,  # now a structured dict
            "file_processed": file.filename,
        }

    except Exception as e:
        logger.error(f"Error processing document: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {e}",
        )

    finally:
        # Cleanup uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                logger.warning(f"Failed to remove temporary file: {file_path}")