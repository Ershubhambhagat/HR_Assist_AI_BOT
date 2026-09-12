"""5 warp the retriver as a tool so agent can call"""
from langchain.tools import tool

def create_search_tool(retriver):
    """Return a tool function so serch the hr policy documnet """

    @tool
    def search_hr_policy(question : str)->str:
        """search a he policy document for information 
        about leave ,work from Home and holiday and other ralated to HR
        """
        matching_chunk=retriver.invoke(question)
        return"\n\n".join(chunk.page_content for chunk in matching_chunk)
    return search_hr_policy