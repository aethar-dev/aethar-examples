# Aethar + LangChain

Use Aethar APIs with LangChain via native MCP support — no wrapper package needed.

## Setup

```bash
pip install langchain langchain-anthropic langchain-community mcp
export ANTHROPIC_API_KEY=your_anthropic_key
export AETHAR_API_KEY=your_aethar_key
```

## Run

```bash
python langchain/mcp_agent.py
```

## How it works

LangChain's `MCPToolkit` connects to Aethar's MCP endpoints directly. All API endpoints are exposed as callable tools that the LLM can use autonomously.

Available MCP servers:
- `https://salary.wageapi.com/api/mcp` — salary data
- `https://col.wageapi.com/api/mcp` — cost of living
- `https://skills.wageapi.com/api/mcp` — skills taxonomy
- `https://einvoice.aethar.dev/api/mcp` — EU e-invoicing
- `https://eurostat.wageapi.com/api/mcp` — EU economic stats

## Get an API key

Free at [console.aethar.dev](https://console.aethar.dev)
