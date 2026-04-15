from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain import HuggingFaceHub
from langchain.chains import RetrievalQA
from langchain.vectorstores import Chroma
from langchain.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()

os.environ['HUGGINGFACEHUB_API_TOKEN']=os.getenv('huggingfacetoken')
loader = PyPDFLoader('Python Programming1book.pdf')
docs = loader.load()
Text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
split_docs = Text_splitter.split_documents(docs)


embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma.from_documents(split_docs, embedding_function)

# llm = HuggingFaceHub(
#     repo_id="deepseek-ai/DeepSeek-R1",
#     model_kwargs={"temperature": 0.3, "max_length": 500},
#     huggingfacehub_api_token=os.getenv('HUGGINGFACEHUB_API_TOKEN')
# )

llm=Ollama(model='llama2')

prompt = ChatPromptTemplate.from_template(
    '''Answer the question based on the context. Think step by step before providing a detailed answer.
       I will tip you 1000 if the user finds the answer helpful.
       <context>{context}</context>
       Question={query}
    '''
)


retriever = db.as_retriever()


retriever_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)


st.write('LLM MODEL')
input_text = st.text_input('Please ask your question')
submit = st.button('Submit')

if input_text and submit:
    response = retriever_chain.invoke({"query": input_text, "max_output": 100})

    st.success(response["result"])



