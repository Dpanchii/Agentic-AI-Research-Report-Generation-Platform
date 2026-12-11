import os
import math
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from ddgs import DDGS

load_dotenv()
# key = os.getenv("GROQ_API_KEY")
# print(len(key))
# print(key)

# ---------------------------------------------------------
# TOOL 1: Web Search
# ---------------------------------------------------------

def search_web(query: str) -> str:
    """
    Search the web for current and up-to-date financial information.

    Use this tool when the user asks for information that may change
    over time, including stock prices, company information, financial
    news, market conditions, bank interest rates, RBI announcements,
    government financial policies, and other current financial events.

    Examples:
        - "What is the current price of TCS?"
        - "Why did the Indian stock market fall today?"
        - "What is the latest news about RBI?"
        - "What is the current FD rate of SBI?"

    Args:
        query: A clear and specific search query.

    Returns:
        Relevant web search results containing titles, information,
        and URLs.
    """

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No relevant information found."

        output = []

        for result in results:
            title = result.get("title", "")
            body = result.get("body", "")
            url = result.get("href", "")

            output.append(
                f"Title: {title}\n"
                f"Information: {body}\n"
                f"URL: {url}\n"
            )

        return "\n".join(output)

    except Exception as e:
        return f"An error occurred during the web search: {str(e)}"


def calculate_finance(
    calculation_type: str,
    amount: float,
    annual_rate: float,
    tenure: float,
    compounding_frequency: int = 1
) -> str:
    """
    2. calculate_finance

Use this tool for financial calculations.

For EMI:
- calculation_type = "emi"
- amount = loan amount
- annual_rate = annual interest rate
- tenure = loan tenure in months

For compound interest:
- calculation_type = "compound_interest"
- amount = initial investment
- annual_rate = annual interest rate
- tenure = duration in years
- compounding_frequency = number of compounding periods per year

For SIP:
- calculation_type = "sip"
- amount = monthly SIP investment
- annual_rate = expected annual return
- tenure = investment duration in years

Always provide all required arguments when calling this tool.
    """

    try:

        # EMI
        if calculation_type.lower() == "emi":

            loan_amount = amount
            months = int(tenure)

            monthly_rate = annual_rate / (12 * 100)

            if monthly_rate == 0:
                emi = loan_amount / months
            else:
                emi = (
                    loan_amount
                    * monthly_rate
                    * (1 + monthly_rate) ** months
                ) / (
                    (1 + monthly_rate) ** months - 1
                )

            total_payment = emi * months
            total_interest = total_payment - loan_amount

            return (
                f"Loan Amount: ₹{loan_amount:,.2f}\n"
                f"Annual Interest Rate: {annual_rate}%\n"
                f"Tenure: {months} months\n"
                f"Monthly EMI: ₹{emi:,.2f}\n"
                f"Total Interest: ₹{total_interest:,.2f}\n"
                f"Total Payment: ₹{total_payment:,.2f}"
            )

        # Compound Interest
        elif calculation_type.lower() == "compound_interest":

            principal = amount
            rate = annual_rate / 100
            years = tenure
            frequency = compounding_frequency

            future_value = (
                principal
                * (1 + rate / frequency)
                ** (frequency * years)
            )

            interest_earned = future_value - principal

            return (
                f"Initial Investment: ₹{principal:,.2f}\n"
                f"Annual Rate: {annual_rate}%\n"
                f"Duration: {years} years\n"
                f"Compounding Frequency: {frequency} times/year\n"
                f"Future Value: ₹{future_value:,.2f}\n"
                f"Interest Earned: ₹{interest_earned:,.2f}"
            )

        # SIP
        elif calculation_type.lower() == "sip":

            monthly_investment = amount
            monthly_rate = annual_rate / (12 * 100)
            months = int(tenure * 12)

            if monthly_rate == 0:
                future_value = monthly_investment * months
            else:
                future_value = (
                    monthly_investment
                    * (
                        ((1 + monthly_rate) ** months - 1)
                        / monthly_rate
                    )
                    * (1 + monthly_rate)
                )

            total_investment = monthly_investment * months
            estimated_returns = future_value - total_investment

            return (
                f"Monthly SIP: ₹{monthly_investment:,.2f}\n"
                f"Expected Annual Return: {annual_rate}%\n"
                f"Duration: {tenure} years\n"
                f"Total Investment: ₹{total_investment:,.2f}\n"
                f"Estimated Returns: ₹{estimated_returns:,.2f}\n"
                f"Estimated Future Value: ₹{future_value:,.2f}\n\n"
                f"Note: SIP returns are estimates and are not guaranteed."
            )

        else:
            return (
                "Invalid calculation type. "
                "Use 'emi', 'compound_interest', or 'sip'."
            )

    except Exception as e:
        return f"Calculation error: {str(e)}"


# ---------------------------------------------------------
# FINANCIAL ASSISTANT AGENT
# ---------------------------------------------------------

finance_assistant_agent = LlmAgent(
    name="Finance_Assistant_Agent",

    model=LiteLlm(
    model="groq/qwen/qwen3.6-27b",
    reasoning_effort="none",
     max_tokens=500
    ),

    description=(
        "A financial assistant that provides current financial "
        "information and performs financial calculations."
    ),

    instruction="""
    You are a financial assistant.

    You have two tools.

    1. search_web
    Use it for current financial information such as:
    - stock prices
    - financial news
    - bank interest rates
    - market information

    2. calculate_finance
    Use it for:
    - EMI
    - compound interest
    - SIP returns

    Choose the appropriate tool for the user's question.

    Use search_web when current information is required.
    Use calculate_finance for mathematical calculations.

    Clearly state assumptions in financial calculations.
    Investment returns are estimates and are not guaranteed.
    """,

    tools=[
        search_web,
        calculate_finance
    ],
)

root_agent = finance_assistant_agent