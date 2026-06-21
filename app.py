import os
from dotenv import load_dotenv
load_dotenv()
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"]="true"
import streamlit as st
from langchain_ollama import ChatOllama
llm=ChatOllama(model="gemma:2b")
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
##prompt template
prompt=ChatPromptTemplate.from_messages([
    ("system","you are a helpful assistant.Please respond to the question asked"),
    ("human","Question:{question}")
])
##streamlit
st.title("Langchain GenAi app Demo With Gemma:2b")
input_text=st.text_input("What question you have in your mind?")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser
if input_text:
    st.write( chain.invoke({"question":input_text}))