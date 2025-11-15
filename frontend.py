# frontend.py
import streamlit as st
from history import is_existing_user
from agents import HumanMessage
from superagent import invoke_agent

st.set_page_config(page_title="AI Assistant", layout="wide")
st.markdown("<h2 style='text-align:center;'>💬 AI Assistant</h2>", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown("## Options")
    if st.button("New Chat"):
        if "chat_history" in st.session_state:
            st.session_state.chat_history = []
        if "username" in st.session_state:
            del st.session_state.username
        st.rerun()

# -------------------- LOGIN --------------------
if "username" not in st.session_state:
    user_type = st.radio("Are you an existing user or new?", ["New", "Existing"], horizontal=True)
    name_input = st.text_input("Enter your full name:")

    if name_input:
        name_input = name_input.strip()
        if user_type == "Existing" and not is_existing_user(name_input):
            st.error("User not found! Please select correct option.")
        else:
            st.session_state.username = name_input
            st.success(f"Welcome {st.session_state.username}!")
            st.rerun()

# -------------------- CHAT --------------------
username = st.session_state.get("username")
if username:
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.chat_history:
            with st.chat_message("user" if isinstance(msg, HumanMessage) else "assistant"):
                st.markdown(msg.content)

    user_input = st.chat_input("Your message...")
    if user_input:
        st.session_state.chat_history.append(HumanMessage(content=user_input))
        with chat_container:
            with st.chat_message("user"):
                st.markdown(user_input)

        try:
            result = invoke_agent(st.session_state.chat_history, username)
            bot_reply = result["messages"][-1]
            st.session_state.chat_history.append(bot_reply)
            with chat_container:
                with st.chat_message("assistant"):
                    st.markdown(bot_reply.content)
        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.warning("Please login to start chat.")