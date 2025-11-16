from crewai import Task
from agents import research_agent, content_writer

research_tasks = Task(
    description=("""
                 1.Conduct comprehensive research on {topic} including:
                    — Recent developments and news
                    — Key industry trends and innovations
                    — Expert opinions and analyses
                    — Statistical data and market insights
                2. Evaluate source credibility and fact—check all information
                3. Organize findings into a structured research brief
                4. Include all relevant citations and sources
                 """),
    expected_output = """
                A detailed research report containing:
                — Executive summary of key findings
                — Comprehensive analysis of current trends and developments
                — List of verified facts and statistics
                — All citations and links to original sources
                — Clear categorization of main themes and patterns
                Please format with clear sections and bullet points for easy reference.""",
    agent=research_agent
)

writer_tasks = Task(
    description=("""
                Using the research brief provided, create an engaging blog post that:
                1. Transforms technical information into accessible content
                2. Maintains all factual accuracy and citations from the research
                3.Includes:
                    — Attention—grabbing introduction
                    — Well—structured body sections with clear headings
                    — Compelling conclusion
                4.Preserves all source citations in (Source: URL I format
                5.Includes a References section at the end"""),
    expected_output ="""
    A polished blog post in markdown format that:
    Engages readers while maintaining accuracy
    — Contains properly structured sections
    — Includes Inline citations hyperlinked to the original source url
    — Presents information in an accessible yet informative way
    — Follows proper markdown formatting, use HI for the title and
    H3 for the sub—sections
    """,
agent = content_writer,
output_file='{topic}-blog-post.md'
    )