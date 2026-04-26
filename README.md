# 📈 Financial Agentic AI

A multi-agent financial assistant powered by Phidata and Groq that analyzes stocks, fetches analyst recommendations, and searches the web for latest financial news — all accessible through an interactive Phidata Playground UI.

## How It Works

Three agents collaborate to answer your financial queries:

1. **Web Search Agent** — searches the web using DuckDuckGo for latest financial news and information
2. **Finance Agent** — fetches stock data, analyst recommendations, fundamentals, and technical indicators via YFinance
3. **Multi-Agent Coordinator** — combines both agents to deliver comprehensive, beginner-friendly financial analysis

## Features

- Groq-powered LLMs (no OpenAI key needed)
- Real-time stock data via YFinance
- Web search via DuckDuckGo
- Interactive Phidata Playground UI
- Beginner-friendly explanations with tables and summaries

## Tech Stack

- [Phidata](https://docs.phidata.com/) — multi-agent framework and playground UI
- [Groq](https://groq.com/) — LLM inference
- [YFinance](https://github.com/ranaroussi/yfinance) — stock market data
- [DuckDuckGo Search](https://github.com/deedy5/duckduckgo_search) — web search

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/maryamasifaziz/financial-agentic-ai.git
cd financial-agentic-ai
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API keys

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_groq_api_key_here
PHI_API_KEY=your_phidata_api_key_here
```

Get your Phidata API key at [phidata.app](https://phidata.app).

### 5. Run the playground

```bash
python playground.py
```

Then open [https://phidata.app/playground](https://phidata.app/playground) and connect to `localhost:7777`.

## Sample Queries

- *Summarize analyst recommendations and latest news for AAPL*
- *What are the key financial metrics for TSLA?*
- *Is MSFT a good buy right now?*
