"""1 Read the Documnet from data folder"""

from langchain_community import TextLoader
from HR_Assist import config

def load_document(file_path:str =config.data_file_path):
    """load the text file path and return as """
    loader=TextLoader(file_path,encoding="utf-8")
    return loader.load()