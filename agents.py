import  json
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from prompts import AGENT_PROMPTS
from history import get_user_folder, get_status, update_status
from summary import save_summary, load_summary

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0 , max_output_tokens=1024)


def get_active_agent(username):
    status = get_status(username)
    if not status["personal_info"]:
        return "personal_info"
    elif not status["planner_done"]:
        return "planner"
    else:
        return "daily_task"


def stream_model(messages):
    full_text = ""
    for chunk in model.stream(messages):
        if chunk.content:
            full_text += chunk.content
    return AIMessage(content=full_text)

def call_model(state, agent, username):
    system_prompt = AGENT_PROMPTS[agent]

    if agent == "personal_info":
        personal = load_summary("personal_info", username)
        if personal:
            system_prompt += f"\n\nPreviously collected info: {json.dumps(personal)}"
    elif agent == "planner":
        personal = load_summary("personal_info", username)
        if personal:
            system_prompt += f"\n\nUser's goal info: {json.dumps(personal)}"
    elif agent == "daily_task":
        status = get_status(username)
        system_prompt += f"\n\nCurrent progress: Day {status['current_day']}"
        planner = load_summary("planner", username)
        if planner:
            system_prompt += f"\nWeekly planner: {planner.get('monthly_roadmap','')}"

    messages = [SystemMessage(content=system_prompt)] + state["messages"]
    response = stream_model(messages)
    save_summary(agent, response.content, username)

    if agent == "personal_info" and "Summary:" in response.content:
        update_status(username, "personal_info", True)
    elif agent == "planner" and "roadmap confirmed" in response.content.lower():
        update_status(username, "planner_done", True)
    elif agent == "daily_task" and "Feedback:" in response.content:
        update_status(username, "current_day", get_status(username)["current_day"] + 1)

    return {"messages": [response]}