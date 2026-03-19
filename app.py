import os
import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.set_page_config(page_title="Team AI", page_icon="💬")
st.title("Team AI Chat")

# Simple password protection
password = st.text_input("Enter team password", type="password")
if password != st.secrets["APP_PASSWORD"]:
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.responses.create(
            model="gpt-4o",
            input=prompt
        )
        reply = response.output_text
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
