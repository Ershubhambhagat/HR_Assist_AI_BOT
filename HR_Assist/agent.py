"""7 build the agent which will ties the llm and search tools"""

from langchain.agents import create_agent
from HR_Assist import config

def create_hr_agent(llm,tools):
    """return the langchain Agent which can call the tool 
    to answer queries
    """
    return create_agent(model=llm,
                        tools=tools,system_prompt=config.SystemPrompt )