import streamlit as st
from semantic_search import semantic_search
from qa_chain import generate_answer

st.set_page_config(page_title="MongoDB Semantic Chatbot", layout="centered")
st.title("🤖 MongoDB Text Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask a semantic question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            docs = semantic_search(user_input)
            response = generate_answer(user_input, docs)
            st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
