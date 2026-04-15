import requests
import streamlit as st

def get_openAI_response(input_text):
    response = requests.post(
        'http://localhost:8000/essay/invoke', 
        json={"input": {"topics": input_text}}  # Fix JSON format
    )
    
    if response.status_code == 200:
        try:
            data = response.json()
            print("API Response:", data)  # Debugging: Print API response
            return data.get("output", "No output key found")  # Extract response correctly
        except Exception as e:
            return f"JSON Parsing Error: {e}"
    else:
        return f"Error: {response.status_code}, {response.text}"

st.title('LangChain Demo with Llama2 API')
input_text = st.text_input("Type here")

if input_text:
    st.write(get_openAI_response(input_text))
