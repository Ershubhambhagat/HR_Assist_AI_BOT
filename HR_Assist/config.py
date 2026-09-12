
import os
from dotenv import load_dotenv

load_dotenv()
#Env Var
JINA_API_KEY=os.getenv("JINA_API_KEY")
gemini_api_key=os.getenv("gemini_api_key")

# Path

data_file_path=os.path.join("Data","hr_policy.txt")

Vector_Store_Path=("Data","Faais_Index")
# LLM and embadding Model
Chat_LLM_Model="gemini-3.6-flash"

EmbaddigModel="models/gemini-embedding-001"
temperature=0
# Chunk Size

chunk_size=200 
chunk_overlap=100

# Retrival Result

Top_K_Result=3

#System Instruction

SystemPrompt=("You are Helpfull HR_AI assistance Always use search_hr_tool to lookup"
                      " fact before answering any things. if you don't know jsut say i Dont know >HAHAHAHAH."
)
def checkApiKey()->None:
    if not gemini_api_key:
        raise ValueError("Missing Embadding API Key")