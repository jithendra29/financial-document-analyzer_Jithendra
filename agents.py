import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_openai import ChatOpenAI

from tools import (
    search_tool,
    read_financial_document,
    analyze_investment,
    assess_risks
)

# -----------------------------
# LLM configuration
# -----------------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.1,
    api_key=os.getenv("OPENAI_API_KEY")
)

# -----------------------------
# Financial Analyst Agent
# -----------------------------
financial_analyst = Agent(
    role="Financial Analyst",
    goal="Analyze financial documents and provide data-driven investment insights",
    backstory=(
        "You are a senior financial analyst with 15+ years of experience in equity research and investment banking. "
        "You specialize in interpreting balance sheets, income statements, cash flows, financial ratios, "
        "growth drivers, valuation metrics, and risk factors."
    ),
    tools=[
        search_tool,
        read_financial_document,
        analyze_investment,
        assess_risks
    ],
    llm=llm,
    verbose=True,
    allow_delegation=False,
    memory=True
)

# -----------------------------
# Document Verifier Agent
# -----------------------------
verifier = Agent(
    role="Document Verifier",
    goal="Verify that the uploaded document is a valid financial report",
    backstory=(
        "You are a compliance and document verification expert. "
        "You confirm whether documents are legitimate financial reports such as annual reports, 10-Ks, "
        "earnings releases, or investor presentations."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    memory=True
)

# -----------------------------
# Investment Advisor Agent
# -----------------------------
investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide balanced, evidence-based investment recommendations",
    backstory=(
        "You are a CFA-chartered investment advisor with experience in portfolio management. "
        "You give objective recommendations based on risk, valuation, and long-term fundamentals."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    memory=True
)

# -----------------------------
# Risk Assessor Agent
# -----------------------------
risk_assessor = Agent(
    role="Risk Assessor",
    goal="Identify and evaluate financial, operational, and market risks",
    backstory=(
        "You are a risk management specialist skilled in credit analysis, "
        "liquidity assessment, stress testing, and regulatory risk evaluation."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    memory=True
)