import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import time 
import os 

load_dotenv()

parser=StrOutputParser()
llm=ChatGroq(model="meta-llama/llama-4-scout-17b-16e-instruct",api_key=os.environ["GROQ_API_KEY"])

st.title("AI Assistant...")

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please response to the user queries"),
        ("user","Question:{input}")
    ]
)

input=st.text_input("Search the topic you want")
chain=prompt | llm | parser

if st.button("Search"):
    start=time.process_time()
    response=chain.invoke({"input":input})
    st.write(response)
    print("Response time :",time.process_time()-start)