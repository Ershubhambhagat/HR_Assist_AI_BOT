"""8 Marge all the componet and ready to use"""

from HR_Assist import config
from HR_Assist.document_loader import load_document
from HR_Assist.embadding import get_embadding_model
from HR_Assist.llm import get_llm
from HR_Assist.agent import create_hr_agent
from HR_Assist.splitter import spit_into_chunk
from HR_Assist.tools import create_search_tool
from HR_Assist.vector_store import (vactor_store_exist,
                                    build_vector_store,
                                    load_vactor_store,
                                    SaveDataInLocal,
                                    get_retriver
                                    )

def build_vactor_store_for_document(file_path:str =config.data_file_path):
    """load + Split +Embaded the doc +
    reusing the save Index if we have """
    if vactor_store_exist():
        print("Local Vactor store Exist .uisng same ")
        return load_vactor_store()
    print("No Vactor store availabe so creating Vector Store ")
    document=load_document(file_path)
    chunking=spit_into_chunk(document)
    print(f"Loded '{file_path}' split it into {len(chunking)} chunk")
    Vactor_store=build_vector_store(chunking)
    SaveDataInLocal(Vactor_store)
    print("vactor Store build and save in Local ")
    return Vactor_store

def build_hr_assistance(file_path:config.data_file_path):
    """build the full RAG Agent ready to give answer"""
    config.checkApiKey()
    vactor_store=build_vactor_store_for_document(file_path)
    retriver=get_retriver(vactor_store)
    search_tool=create_search_tool(retriver)
    llm=get_llm
    agents=create_hr_agent(
        llm,[search_tool]
    )

def ask(agent, qustion:str)->str:

    """Ask a qustion to a agent and give final result in Txt"""
    response=agent.invoke({"message":[{"role":"user","content":qustion}]})
    return response["messages"][-1].content