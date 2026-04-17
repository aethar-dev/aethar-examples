# Aethar + CrewAI

Build multi-agent economic analysis crews using Aethar APIs via MCP.

## Setup

```bash
pip install crewai crewai-tools
export ANTHROPIC_API_KEY=your_anthropic_key
export AETHAR_API_KEY=your_aethar_key
```

## Run

```bash
python crewai/economic_crew.py
```

## How it works

CrewAI's `MCPServerAdapter` connects to Aethar MCP endpoints. Agents can call any API endpoint as a tool — no wrapper code needed.

## Get an API key

Free at [console.aethar.dev](https://console.aethar.dev)
