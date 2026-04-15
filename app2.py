from langserve import add_routes
import uvicorn
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from fastapi import FastAPI
app=FastAPI(title="langchain serve",version="1.0",description="A Simple Api serve")


llm=Ollama(model="llama2")
prompt=ChatPromptTemplate.from_template("write an essay about {topics} with 100 words")

add_routes(app,prompt|llm|StrOutputParser(),path='/essay')

if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=8000)