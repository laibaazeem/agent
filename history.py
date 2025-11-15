import os, json
HISTORY_DIR = "history"

def get_user_folder(username):
    if not username:
        raise ValueError("Username cannot be None!")
    folder = os.path.join(HISTORY_DIR, username)
    os.makedirs(folder, exist_ok=True)
    return folder

def is_existing_user(username):
    return os.path.exists(os.path.join(HISTORY_DIR, username))

def get_status(username):
    folder = get_user_folder(username)
    status_file = os.path.join(folder, "status.json")
  
    
    status = {"personal_info": False, "planner_done": False, "current_week": 1, "current_day": 1}
    
    if os.path.exists(status_file):
        status.update(json.load(open(status_file, "r", encoding="utf-8")))
    
     
    day_files = [f for f in os.listdir(folder) if f.startswith("day") and f.endswith("_task.json")]
    if day_files:
        max_day = max([int(f.split("day")[1].split("_")[0]) for f in day_files])
        
        status["current_week"] = (max_day - 1) // 7 + 1
        status["current_day"] = max_day % 7 + 1

    return status

def update_status(username, key, value=True):
    status = get_status(username)
    status[key] = value
    status_file = os.path.join(get_user_folder(username), "status.json")
    json.dump(status, open(status_file, "w", encoding="utf-8"), indent=4, ensure_ascii=False)