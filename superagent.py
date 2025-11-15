from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from agents import call_model, get_active_agent
import streamlit as st


workflow = StateGraph(state_schema=MessagesState)


workflow.add_node("model", lambda s: call_model(s, get_active_agent(st.session_state.username), st.session_state.username))
workflow.add_edge(START, "model")
memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

def invoke_agent(messages, username=None):
    if not username:
        username = st.session_state.get("username")
    if not username:
        raise ValueError("Username cannot be None!")
    return app.invoke(
        {"messages": messages},
        config={"configurable": {"thread_id": username}}
    )