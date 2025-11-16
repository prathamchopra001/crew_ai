from crew import crew
from dotenv import load_dotenv
import os

load_dotenv()

topic = input("Enter a topic for the research agent: ")

result = crew.kickoff(inputs={"topic" : topic})

print(result)