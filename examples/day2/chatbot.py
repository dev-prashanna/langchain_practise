from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage 
from dotenv import load_dotenv
import os
load_dotenv()

llm = ChatOpenAI(
    model="llama-3.3-70b-versatile",
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
chathistory=[
    SystemMessage(content="you are a helpful assistant.")
]
while True:
    user_input=input("You:")
    chathistory.append(HumanMessage(content=user_input))
    if user_input=="exit":
        break
    result=llm.invoke(chathistory)
    chathistory.append(AIMessage(content=result.content))
    print("Bot:",result.content)
    print(chathistory)


