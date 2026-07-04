import streamlit as st
import requests

st.title("📄 DocuChat — chat with my notes")

if "history" not in st.session_state:
    st.session_state.history = []

for role, msg in st.session_state.history:
    st.chat_message(role).write(msg)

if q := st.chat_input("Ask about your documents"):
    st.session_state.history.append(("user", q))
    st.chat_message("user").write(q)
    with st.spinner("thinking..."):
        a = requests.post("http://localhost:8000/chat", json={"text": q}).json()["answer"]
    st.session_state.history.append(("assistant", a))
    st.chat_message("assistant").write(a)