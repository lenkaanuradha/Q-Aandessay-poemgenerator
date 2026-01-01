import streamlit as st
import requests

def get_openai_response(input_text):
     response = requests.post("http://localhost:8001/essay/invoke", json={'input':{"topic": input_text}})
     return response.json()['output']['content']

def get_ollama_resonse(input_text):
    response = requests.post("http://localhost:8001/poem/invoke", json={'input':{"topic": input_text}})
    print(response.json()['output'])
    return response.json()['output']['content']

st.title("Get short essays and poems")
input_text1 = st.text_input("Enter topic for essay:")
input_text2 = st.text_input("Enter topic for poem:")

if input_text1:
    st.write(get_openai_response(input_text1))

if input_text2:
    st.write(get_ollama_resonse(input_text2))