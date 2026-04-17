"""Use Aethar APIs with CrewAI via MCP.

CrewAI has native MCP support — configure MCP servers and
agents can call API endpoints autonomously.

Prerequisites:
    pip install crewai crewai-tools

Usage:
    export ANTHROPIC_API_KEY=your_anthropic_key
    export AETHAR_API_KEY=your_aethar_key
    python crewai/economic_crew.py
"""

import os
from crewai import Agent, Task, Crew
from crewai_tools import MCPServerAdapter

AETHAR_KEY = os.environ["AETHAR_API_KEY"]

# Connect to Aethar MCP servers
eurostat_tools = MCPServerAdapter(
    server_url="https://eurostat.wageapi.com/api/mcp",
    headers={"X-API-Key": AETHAR_KEY},
).tools()

wageapi_tools = MCPServerAdapter(
    server_url="https://salary.wageapi.com/api/mcp",
    headers={"X-API-Key": AETHAR_KEY},
).tools()

# Define agents
researcher = Agent(
    role="EU Economic Researcher",
    goal="Gather and analyze EU economic data",
    backstory="Expert analyst with access to Eurostat and salary data APIs.",
    tools=eurostat_tools + wageapi_tools,
    verbose=True,
)

writer = Agent(
    role="Report Writer",
    goal="Write clear, data-driven economic summaries",
    backstory="Experienced economic journalist who transforms data into insights.",
    verbose=True,
)

# Define tasks
research_task = Task(
    description="""
    Research the current economic situation in Poland vs Germany:
    1. Compare GDP (latest quarterly data)
    2. Compare inflation rates
    3. Compare unemployment rates
    4. Compare software developer salaries in both countries

    Provide specific numbers from the API data.
    """,
    expected_output="A structured comparison with specific data points for each metric.",
    agent=researcher,
)

report_task = Task(
    description="Write a 200-word executive summary based on the research findings.",
    expected_output="A concise, professional economic comparison summary.",
    agent=writer,
)

# Run the crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, report_task],
    verbose=True,
)

result = crew.kickoff()
print("\n=== FINAL REPORT ===\n")
print(result)
