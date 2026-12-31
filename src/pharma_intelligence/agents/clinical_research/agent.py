from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from pharma_intelligence.tools.clinicaltrials.tools import search_clinical_trials, retrive_a_trial
from pharma_intelligence.agents.clinical_research.prompts import CLINICAL_RESEARCH_PROMPT

from dotenv import load_dotenv
load_dotenv(".env")

def create_clinical_research_agent():

    llm = ChatOpenAI(model="gpt-5.6-luna", reasoning_effort='none') 



    clinical_tools = [
        search_clinical_trials,
        retrive_a_trial,
    ]

    clinical_agent = create_agent(
        model=llm,
        tools=clinical_tools,
        system_prompt=CLINICAL_RESEARCH_PROMPT
    )

    return clinical_agent
