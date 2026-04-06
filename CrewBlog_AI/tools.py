from langchain_community.tools import DuckDuckGoSearchRun
from crewai.tools import tool


search_tool = DuckDuckGoSearchRun()

@tool
def search(query:str)->str:
    """Search the internet for latest info"""
    return search_tool.run(query)