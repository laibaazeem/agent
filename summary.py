import os, re
from history import get_user_folder, get_status
from tools import extract_roadmap_tool, extract_daily_task_tool
from db_handler import save_personal_info, load_personal_info
from mongo_handler import save_planner, load_planner, save_daily_task, load_daily_task


def save_summary(agent, content, username):
    folder = get_user_folder(username)
    os.makedirs(folder, exist_ok=True)

    if agent == "personal_info":
        save_personal_info(content, username)

    elif agent == "planner":
        existing = load_planner(username) or {}
        extracted = extract_roadmap_tool(content)

        if "Plan Table:" in content:
            existing.setdefault("monthly_roadmap", {})["full_plan"] = extracted
        if "Final Answer:" in content:
            existing["confirmation"] = content.split("Final Answer:")[1].strip()

        
        # Capture each week's block separately until the next "Week X:" or end of text
        weekly_matches = re.findall(r"Week (\d+):\s*(.*?)(?=Week \d+:|Final Answer:|$)", content, re.S)

        if weekly_matches:
            existing.setdefault("weekly_plan", {})
            for week, tasks_text in weekly_matches:
                tasks = extract_roadmap_tool(tasks_text)
                existing["weekly_plan"][f"week{week}"] = tasks

        existing["username"] = username
        save_planner(existing, username)

    elif agent == "daily_task":
        status = get_status(username)
        current_week, current_day = status["current_week"], status["current_day"]

        existing = load_daily_task(username) or {}
        week_key, day_key = f"week{current_week}", f"day{current_day}"
        existing.setdefault(week_key, {}).setdefault(day_key, {})

        extracted = extract_daily_task_tool(content)
        if "### Week" in content or "Tasks" in content:
            existing[week_key][day_key]["tasks"] = extracted

        feedback_match = re.search(r"Feedback:\s*(.+)", content)
        if feedback_match:
            existing[week_key][day_key]["feedback"] = feedback_match.group(1).strip()

        completed_match = re.search(r"Completed:\s*(.+)", content)
        if completed_match:
            existing[week_key][day_key]["completed"] = completed_match.group(1).strip()

        existing["username"] = username
        save_daily_task(existing, username)


def load_summary(agent, username):
    try:
        if agent == "personal_info":
            return load_personal_info(username)
        elif agent == "planner":
            return load_planner(username)
        elif agent == "daily_task":
            return load_daily_task(username)
    except Exception as e:
        print(f"Error loading {agent} for {username}: {e}")
        return {}
