# Financial Document Analyzer - Debug Assignment

AI-powered system built with **CrewAI** that analyzes financial documents (PDF reports, earnings releases, annual statements, etc.) and provides structured insights, key metrics extraction, investment recommendations, and risk assessment.

## Project Overview

The system uses multiple AI agents to:
- Extract text and tables from PDFs
- Analyze financial metrics (revenue, profit, ratios, etc.)
- Generate summaries and investment insights
- Produce structured JSON output

## Features
- PDF document upload & parsing
- Multi-agent CrewAI workflow
- FastAPI-based API interface
- Structured JSON analysis output
- Fallback/mock mode when LLM fails

## Getting Started

### Prerequisites
- Python **3.12** (strongly recommended — avoids many dependency conflicts)
- Git
- OpenAI API key (or Groq/Anthropic key if you switch LLM)

### Setup Instructions (Windows)

1. **Clone the repository**
   ```powershell
   git clone https://github.com/jithendra29/financial-document-analyzer-debug.git
   cd financial-document-analyzer-debug/financial-document-analyzer-debug

2. **Create and activate Python 3.12 virtual environment**
    ```
    py -3.12 -m venv venv312
    .\venv312\Scripts\Activate.ps1
    If activation is blocked:
    Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
3. **Install dependencies**
    ```
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    Common installation issues & fixes
    Microsoft Visual C++ 14.0 or greater is required → Install Visual Studio Build Tools → select "Desktop development with C++"
    onnxruntime / opentelemetry-api / protobuf conflicts → comment out conflicting lines in requirements.txt (opentelemetry* and protobuf) and retry
    chroma-hnswlib build fails → same C++ build tools fix
    pdf parsing errors
    Virtual environment conflicts
    Missing or outdated dependencies
4. **Set API key**
    Create file .env in the project root:
    OPENAI_API_KEY=sk-proj-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    # Optional: disable telemetry warnings
    OTEL_SDK_DISABLED=true
5. **Run the application**
    python main.py
    uvicorn main:app --reload --port 8000
    Open http://127.0.0.1:8000/docs → interactive Swagger UI
6. **Sample Document Analysis**
    Download example PDF:
    Tesla Q2 2025 Update
    Save it as data/TSLA-Q2-2025-Update.pdf
    Run python main.py or use the /upload endpoint
7. **API Endpoints**
    POST /upload
    Content-Type: multipart/form-data
    Form field: file = PDF file
    Response: JSON with analysis result or fallback message
    Expected successful response format
    {
        "status": "success",
        "query": "Analyze this financial document for investment insights",
        "analysis": {
        "summary": "Mock analysis (fallback) for 'data/financial_document_70b48b80-334f-4fcf-9e7c-cf364d7af762.pdf' due to error: litellm.RateLimitError: RateLimitError: OpenAIException - You exceeded your current quota, please check your plan and billing details. For more information on this error, read the docs: https://platform.openai.com/docs/guides/error-codes/api-errors.",
        "financials": {
        "revenue": "$0",
        "profit": "$0",
        "debt": "$0",
        "growth": "0%"
        },
        "strengths": [],
        "weaknesses": [],
        "investment_insights": "No real data available"
        },
        "file_processed": "TSLA-Q2-2025-Update.pdf"
    }
8. **Bugs Fixed & Improvements Made**
    Dependency version conflicts (onnxruntime, opentelemetry-api, protobuf)
    Missing Microsoft C++ Build Tools → required for chroma-hnswlib
    Python version mismatch → fixed by using 3.12
    PDF file path handling issues in tools
I   nefficient/vague agent prompts → added structure, CoT, JSON output enforcement
    Tool registration problems → proper @tool decorator usage
9. **Bonus Points Implemented / Planned**
    Redis Queue / Celery for concurrent requests (planned)
    SQLite storage for analysis results (planned)

    

