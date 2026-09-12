"""2 Chop the data in small amount in chunk"""

from langchain_text_splitters import RecursiveCharacterTextSplitter

from HR_Assist import config

def spit_into_chunk(document):
    """Split data in Small Pices"""
    Text_Splitter=RecursiveCharacterTextSplitter(
        chunk_size=config.chunk_size,
        chunk_overlap=config.chunk_overlap
    )
    return Text_Splitter.split_documents(document)