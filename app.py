from google import genai
from dotenv import load_dotenv
import os
import streamlit as st
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
if "messages" not in st.session_state:
    st.session_state.messages = []

for mssg in st.session_state.messages:
    with st.chat_message(mssg["role"]):
        st.markdown(mssg["content"])


user_input = st.chat_input("Write your prompt here!")

if user_input:
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })
    with st.chat_message("user"):
        st.markdown(user_input)
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input
    )
    st.session_state.messages.append({
        "role":"ai",
        "content":response.text
    })
    with st.chat_message("ai"):
        st.markdown(response.text)
