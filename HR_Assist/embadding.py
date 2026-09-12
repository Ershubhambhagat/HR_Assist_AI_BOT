"""3 Turn data into embedding or vector """


from langchain_google_genai import GoogleGenerativeAIEmbeddings

from HR_Assist import config
def get_embadding_model():
    return GoogleGenerativeAIEmbeddings(model=config.EmbaddigModel)
    