from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()

data = TextLoader("Document_loaders/notes.txt", encoding="utf-8")

docs = data.load()


    
template = ChatPromptTemplate.from_messages(
    [("system", "you are an AI that summarizes the text"), 
     ("human", "{data}")]

)

model = init_chat_model(
    "openai:gpt-4.1-mini",
)

prompt = template.format_messages(data=docs[0].page_content)

response = model.invoke(prompt) 

print(response.content)