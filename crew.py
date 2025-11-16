from crewai import Crew
from agents import research_agent, content_writer
from tasks import research_tasks, writer_tasks

crew = Crew(
    agents=[research_agent, content_writer],
    tasks=[research_tasks, writer_tasks],
    verbose=True
)