"""Use Aethar APIs with LangChain via MCP.

LangChain has native MCP support — no wrapper package needed.
Just point it at any Aethar MCP endpoint.

Prerequisites:
    pip install langchain langchain-anthropic mcp

Usage:
    export ANTHROPIC_API_KEY=your_anthropic_key
    export AETHAR_API_KEY=your_aethar_key
    python langchain/mcp_agent.py
"""

import asyncio
import os

from langchain_anthropic import ChatAnthropic
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools.mcp import MCPToolkit

AETHAR_KEY = os.environ["AETHAR_API_KEY"]

MCP_SERVERS = {
    "eurostat": {
        "url": "https://eurostat.wageapi.com/api/mcp",
        "headers": {"X-API-Key": AETHAR_KEY},
    },
    "wageapi": {
        "url": "https://salary.wageapi.com/api/mcp",
        "headers": {"X-API-Key": AETHAR_KEY},
    },
}


async def main():
    # Connect to Aethar MCP servers
    toolkit = MCPToolkit(servers=MCP_SERVERS)
    tools = await toolkit.get_tools()
    print(f"Loaded {len(tools)} tools from Aethar MCP servers\n")

    # Create agent
    llm = ChatAnthropic(model="claude-sonnet-4-20250514")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful economic analyst. Use the available tools to answer questions with real data."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    agent = create_tool_calling_agent(llm, tools, prompt)
    executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    # Ask questions
    result = await executor.ainvoke({
        "input": "Compare GDP growth between Germany and Poland over the last 2 years"
    })
    print("\n", result["output"])


if __name__ == "__main__":
    asyncio.run(main())
