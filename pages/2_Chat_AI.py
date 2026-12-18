import streamlit as st
from groq import Groq

st.set_page_config(page_title="Chat AI", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please log in on the main page to use the AI chat.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title(":rainbow[AI Assistant]")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=st.session_state.messages,
    )
    reply = completion.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
