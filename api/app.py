from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from langserve  import add_routes
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
print("API Key loaded:", api_key)

app = FastAPI(
    title="langchain Server",
    version ="1.0",
    description="An API server for LangChain functionalities.",
)

add_routes(
    app,
    ChatOpenAI(),
    path = "/openai"
)

model = ChatOpenAI(temperature=0, model="gpt-4.1-mini", api_key=api_key)

llm = ChatOllama(
    model="llama2:latest",
    base_url="http://localhost:11434"
)


prompt1= ChatPromptTemplate.from_template("Write a good essay about {topic} in less than 100 words")
prompt2= ChatPromptTemplate.from_template("Write a poem about {topic} in less than 50 words")

add_routes(
    app,
    prompt1 | model,
    path="/essay"
)

add_routes(
    app,
    prompt2 | llm,
    path="/poem"
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8001)

