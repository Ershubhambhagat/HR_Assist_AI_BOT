"""6 Connect the LLM (the "brian" of Assistant)"""

from langchain_google_genai import ChatGoogleGenerativeAI
from HR_Assist import config

def get_llm():
    """return a genAI chat Model"""
    return (ChatGoogleGenerativeAI(
        model=config.Chat_LLM_Model,
        temperature=config.temperature
    ))