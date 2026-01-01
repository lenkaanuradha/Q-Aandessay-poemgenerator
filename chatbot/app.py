from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI;
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that helps people find information."),
        ("user", "Question: {question}"),
    ]
)

llm = ChatOpenAI(temperature=0, model="gpt-4.1-mini")
output_parser = StrOutputParser()
chain = prompt_template | llm | output_parser


import streamlit as st
st.title("Q&A Chatbot")
question = st.text_input("Enter your question:")
if question:
   response = chain.invoke({"question": question})
   st.write("Answer:", response)