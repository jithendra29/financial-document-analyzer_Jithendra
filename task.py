from crewai import Task
from agents import financial_analyst, verifier

# -----------------------------
# Document Verification Task
# -----------------------------
verification = Task(
    description=(
        "You are given a financial document file path: {file_path}.\n\n"
        "1. Use the Financial Document Reader tool to extract the text.\n"
        "2. Verify whether the document appears to be a legitimate financial report "
        "(e.g., annual report, earnings report, 10-K, balance sheet, etc.).\n"
        "3. If it is not financial in nature, clearly state that.\n"
        "4. If it is valid, summarize the type of report and major sections found.\n\n"
        "User Query: {query}"
    ),
    expected_output=(
        "A structured response including:\n"
        "- Document Type\n"
        "- Key Sections Identified\n"
        "- Verification Status (Valid Financial Document or Not)\n"
        "- Brief Explanation"
    ),
    agent=verifier,
    async_execution=False,
)

# -----------------------------
# Financial Analysis Task
# -----------------------------
analyze_financial_document = Task(
    description=(
        "You are given a financial document file path: {file_path}.\n\n"
        "Steps:\n"
        "1. Use the Financial Document Reader tool to extract full text.\n"
        "2. Analyze the financial performance including revenue, profit, debt, and growth trends.\n"
        "3. Identify strengths and weaknesses.\n"
        "4. Assess financial health using available indicators.\n"
        "5. Provide a balanced investment perspective based only on the document.\n\n"
        "User Query: {query}"
    ),
    expected_output=(
        "A structured financial analysis including:\n"
        "- Executive Summary\n"
        "- Financial Strengths\n"
        "- Financial Weaknesses\n"
        "- Key Metrics Mentioned\n"
        "- Investment Outlook (Balanced & Evidence-Based)"
    ),
    agent=financial_analyst,
    async_execution=False,
)

# -----------------------------
# Risk Assessment Task
# -----------------------------
risk_assessment = Task(
    description=(
        "You are given a financial document file path: {file_path}.\n\n"
        "1. Extract the document text using the Financial Document Reader tool.\n"
        "2. Identify financial, operational, and market risks explicitly mentioned.\n"
        "3. Highlight debt levels, liabilities, uncertainties, and regulatory concerns.\n"
        "4. Provide a clear, realistic risk evaluation based on the document.\n\n"
        "User Query: {query}"
    ),
    expected_output=(
        "A structured risk report including:\n"
        "- Identified Risk Factors\n"
        "- Severity Assessment (Low/Medium/High if inferable)\n"
        "- Potential Impact\n"
        "- Risk Mitigation Considerations (if mentioned)"
    ),
    agent=financial_analyst,
    async_execution=False,
)