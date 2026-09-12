"""4 Store Data in Local """

import os
from langchain_community.vectorstores import FAISS
from HR_Assist import config
from HR_Assist.embadding import get_embadding_model

def build_vector_store(chunks):
    "Bulding FAISS index"
    embadding_model=get_embadding_model()
    vactor_store=FAISS.from_documents(documents=chunks,embedding=embadding_model)
    return (vactor_store)

def SaveDataInLocal(vector_Store,path:str=config.Vector_Store_Path):
    """save the vector data in local so don't rebuild"""
    vector_Store.save_local(path)

def load_vactor_store(path :str=config.Vector_Store_Path):
    """Load Vactor Store save Data """
    embedding_model=get_embadding_model()
    return FAISS.load_local(path,embedding_model,allow_dangerous_deserialization=True)

def vactor_store_exist(path: str=config.Vector_Store_Path)->bool:
    """check the FAISS Index already available or not """
    return os.path.exists(os.path.join(path,"Faais_Index.faiss"))

def get_retriver(vactor_store,k:int =config.Top_K_Result):
    """Turn a vactor store as a retriver that can return to k matching result"""
    return vactor_store.as_retriever(search_kwargs={"k":k})
