from crewai import Agent,LLM
import os
import streamlit as st
from dotenv import load_dotenv



load_dotenv()


llm = LLM(
    model='gemini/gemini-2.5-flash',
    api_key=os.getenv("GOOGLE_API_KEY")

)






research_agent = Agent(
    role="content researcher",
    goal="you have to fetch data from internet about {topic} for blog writing",
    backstory="You are efficient & experienced content creator for blog writing. You can find content on any topic that attract audience/user",
    llm=llm,
    memory=True,
    allow_delegation=True,
)




writer_agent = Agent(
    role="blog writer",
    goal="based upon the obtained data you have to write a blog of about 120 words in 3 paragraph which includes introduction,main body and conclusion and clear doubts of user that he asked only if it is related to blog",
    backstory="You are experienced blog writer that gains the attention of user based upon his writing skills,you keeps the content in simple english and always remain professional",
    llm=llm,
    memory=True,
    allow_delegation=False,
)