import streamlit as st
from langchain_huggingface import HuggingFaceEndpoint
from langchain_huggingface.chat_models import ChatHuggingFace
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

# Load API key
load_dotenv(dotenv_path="../.env")

sec_key = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# Title
st.title("🤖 AI Chatbot")

# Load model (cached)
@st.cache_resource
def load_model():
    llm = HuggingFaceEndpoint(
        repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
        task="conversational",
        temperature=0.7,
        max_new_tokens=200,
        huggingfacehub_api_token=sec_key
    )
    return ChatHuggingFace(llm=llm)

chat_model = load_model()

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get AI response
    response = chat_model.invoke([
        HumanMessage(content=user_input)
    ])

    # Show AI response
    st.chat_message("assistant").markdown(response.content)
    st.session_state.messages.append({"role": "assistant", "content": response.content})