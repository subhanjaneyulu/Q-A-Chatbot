import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

import os 
from dotenv import load_dotenv

load_dotenv()

##TRACING PROJECT WITH USING LANGSMITH 

os.environ["LANGCHAIN_API_KEY"]=os.getenv('LANGCHAIN_API_KEY')
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]="chatbot with google_gemini"

##Prompt 
prompt=ChatPromptTemplate(
    [
        ("system","You are a helpful assistant, Please respond user Questions."),
        ("user","Question:{question}")
    ]
)

## creating function
def get_response(question,api_key,llm,temparature,max_tokens):
    google_api_key=api_key=api_key
    llm=ChatGoogleGenerativeAI(model=llm )
    output_parser=StrOutputParser()
    chain=prompt|llm|output_parser
    answer=chain.invoke({'question':question})
    return answer


##Title of the app
st.title("Enhanced Q&A ChatBot")

##sidebar 
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("Enter your Google_api_key:",type="password")

##drop down create 
llm=st.sidebar.selectbox('Select Google_AI_Model',["gemini-2.5-flash","gemini-2.5-pro","gemini-2.0-flash"])

##adjust rsponse parameters
temparature=st.sidebar.slider("Temparature",min_value=0.0,max_value=1.0,value=0.7)
max_tokens=st.sidebar.slider('Max Tokens', min_value=50,max_value=300,value=150)

##main_interface
st.write('Go ahead and ask any question')
user_input=st.text_input('You:')

if user_input:
    response=get_response(user_input,api_key,llm,temparature,max_tokens)
    st.write(response)
else:
    st.write('Please provide the Query')
