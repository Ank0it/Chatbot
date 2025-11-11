from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
## Streamlit framework
st.title("Simple Chatbot with Langchain and Google Gemini")
input_text=st.text_input("Search your question:")

## Google Gemini LLM - Try gemini-pro
llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

## Prompt Template
prompt=ChatPromptTemplate.from_messages(
    [
       ("system","You are a helpful assistant. Please respond to user queries"),
       ("user","Question: {question}")
    ]
)

output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    try:
        st.write(chain.invoke({'question':input_text}))
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Please verify your Google API key")