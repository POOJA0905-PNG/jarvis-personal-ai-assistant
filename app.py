import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Jarvis AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Jarvis – Personal AI Assistant")
st.write("Ask anything. Powered by a self-hosted LLM.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your question here...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send request to backend
    with st.chat_message("assistant"):
        with st.spinner("Jarvis is thinking..."):
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"query": user_input}
            )

            answer = response.json()["response"]
            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
