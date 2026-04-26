from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools

load_dotenv()

# Web Search Agent
web_search_agent = Agent(
    name="Web Search Agent",
    role="Search the web for latest and accurate financial news and information",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo()],
    instructions=[
        "Always include sources and links in your answer",
        "Prefer recent and finance-related news",
        "Write clear, short paragraphs so that beginners can understand"
    ],
    show_tool_calls=True,
    markdown=True,
)

# Finance Agent
finance_agent = Agent(
    name="Finance AI Agent",
    role="Analyze stocks, provide recommendations, and explain financial metrics",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
            technical_indicators=True,
            historical_prices=True
        )
    ],
    instructions=[
        "Use tables to display numerical data whenever possible.",
        "Explain important terms in simple language as if teaching a 10 year old.",
        "Always talk about upside potential and risks."
    ],
    show_tool_calls=True,
    markdown=True,
)

# Multi-Agent Coordinator
multi_ai_agent = Agent(
    name="Multi Agent Financial Assistant",
    model=Groq(id="llama-3.3-70b-versatile"),
    team=[web_search_agent, finance_agent],
    instructions=[
        "Always combine web news with financial data before answering.",
        "First collect information from both agents then summarize.",
        "Always include sources and use tables where helpful.",
        "Explain things in simple terms, suitable for beginners."
    ],
    show_tool_calls=True,
    markdown=True,
)

if __name__ == "__main__":
    user_query = (
        "Summarize analyst recommendations and share latest news from AAPL. "
        "Explain in simple language so that a beginner can understand."
    )
    multi_ai_agent.print_response(user_query, stream=True)