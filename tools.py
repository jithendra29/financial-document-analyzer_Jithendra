import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import SerperDevTool
from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader

# -----------------------------
# Search Tool (already correct)
# -----------------------------
search_tool = SerperDevTool()

# -----------------------------
# Financial Document Reader
# -----------------------------
@tool("Financial Document Reader")
def read_financial_document(path: str) -> str:
    """
    Extracts clean text from a PDF financial document.
    Input: full file path string.
    Output: cleaned full text string.
    """
    if not os.path.exists(path):
        return f"Error: PDF file not found at '{path}'."

    try:
        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""
        for doc in docs:
            content = doc.page_content.strip()
            content = "\n".join(
                line.strip()
                for line in content.splitlines()
                if line.strip()
            )
            full_report += content + "\n\n"

        cleaned = full_report.strip()
        return cleaned if cleaned else "No readable text found in PDF."

    except Exception as e:
        return f"Error reading PDF: {str(e)}"


# -----------------------------
# Investment Analysis Tool
# -----------------------------
@tool("Investment Analysis Tool")
def analyze_investment(financial_document_text: str) -> str:
    """
    Analyzes financial text for investment insights.
    Input: full cleaned document text string.
    Output: summary and recommendation string.
    """
    if not financial_document_text or len(financial_document_text.strip()) < 100:
        return "Document content too short or empty for analysis."

    keywords = {
        "positive": ["growth", "profit", "revenue increase", "strong", "positive outlook"],
        "negative": ["loss", "decline", "debt", "risk", "litigation", "weak"]
    }

    summary = "Key investment observations:\n"
    text_lower = financial_document_text.lower()

    for category, words in keywords.items():
        found = [w for w in words if w in text_lower]
        if found:
            summary += f"- {category.capitalize()}: mentions of {', '.join(found[:3])}\n"

    summary += "\nPreliminary recommendation: More detailed analysis recommended."
    return summary.strip()


# -----------------------------
# Risk Assessment Tool
# -----------------------------
@tool("Risk Assessment Tool")
def assess_risks(financial_document_text: str) -> str:
    """
    Identifies potential financial and operational risks from document text.
    Input: full cleaned text string.
    Output: risk summary string.
    """
    if not financial_document_text or len(financial_document_text.strip()) < 100:
        return "Document content too short for risk assessment."

    risk_keywords = [
        "debt", "liability", "loss", "decline",
        "risk", "uncertainty", "litigation",
        "default", "downgrade"
    ]

    risks_found = []
    lines = financial_document_text.splitlines()

    for line in lines:
        lower = line.lower()
        for kw in risk_keywords:
            if kw in lower and line.strip() not in risks_found:
                risks_found.append(line.strip()[:150])

    if not risks_found:
        return "No clear risk indicators found in the document."

    result = "Potential risks identified:\n"
    for r in risks_found[:6]:
        result += f"- {r}...\n"

    result += "\nRecommendation: Review full document and external sources for complete risk profile."
    return result.strip()