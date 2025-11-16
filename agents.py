from crewai import Agent
from crewai_tools import SerperDevTool
from crewai import LLM

llm = LLM(
    model="ollama/llama3.1:8b",
    base_url="http://localhost:11434"
    )

search_tool = SerperDevTool(
    n_results=50
)

research_agent = Agent(
    role="Senior Researcher",
    goal="Research, Analyse and sumthsize comprehensive information on {topic} from the reliable web sources",
    backstory="You're an expert research analyst with advanced web research skills."
               "You excel at finding, analyzing, and synthesizing information from "
               "across the internet using search toots. You're skilled at"
               "distinguishing reliable sources from unreliable ones, "
               "fact—checking, cross—referencing inforrption, and"
               "identifying key patterns and insights. provide "
               "well-organized research briefs with proper citations"
               "and source verification. Your analysis includes both"
               "raw data and interpreted insights, making complex"
               "information accessible and actionable." ,
    allow_delegration = False,
    versbose = True,
    tools = [search_tool],
    llm = llm
)


content_writer = Agent(
    role="Content Writer",
    goal="Create a detailed and engaging article on {topic} based on the research provided by the Research Agent.",
    backstory="You're a skilled content writer specialized in creating"
               "engaging, accessible content from technical research. "
               "You work closely with the Senior Research Analyst and excel at maintaining the perfect "
               "balance between informative and entertaining writing,"
               "while ensuring all facts and citation! from the research "
               "are properly incorporated. You have a talent for making"
               "complex topics approachable without oversimplifying them." ,
    allow_delegration = False,
    versbose = True,
    llm = llm
)