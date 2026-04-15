from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from langchain_community.llms import Ollama # ✅ Correct import

st.title('Simple LangChain with Ollama')  # ✅ Fixed typo

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "you are maths tutor, please respond the user question"),
        ("user", "question: {question}")
    ]
)

input_text = st.text_input('Search the topics')

llm = Ollama(model="llama2")  # ✅ Correct model name
output_parse = StrOutputParser()
chain = prompt | llm | output_parse

if input_text:
    st.write(chain.invoke({'question': input_text}))
