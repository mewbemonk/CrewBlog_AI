from crewai import Crew
from agents import research_agent,writer_agent
from tasks import research_task,write_task




crew = Crew(
    agents=[research_agent,writer_agent],
    tasks=[research_task,write_task],
    memory=True,
    cache=True,
    verbose=True
)

res = crew.kickoff(inputs={'topic':'chances of ww-3'})

print(res)