from crewai import Task
from agents import research_agent,writer_agent
from tools import search



research_task = Task(
    description="You have to fetch data from internet about {topic}",
    tools=[search],
    expected_output="You have to prepare data of about 300 words which contains updated data relevent to user needs",
    agent=research_agent
)


write_task  = Task(
    description="ONLY use the research provided. Do not make up",
    expected_output="120-word well-structured report in 3 paragraphs",
    agent=writer_agent,
    context=[research_task]
)
