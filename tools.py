from langchain_core.tools import tool
 
 
def extract_user_info(summary_text):
    info = {}
    for line in summary_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    return info
 
 
@tool
def extract_user_info_tool(summary_text: str) -> dict:
    """
    Extract user information from the summary text.
    Returns a dictionary of key-value pairs.
    """
    return extract_user_info(summary_text)
 
 
def extract_roadmap(summary_text):
    roadmap = {}
    for line in summary_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            roadmap[key.strip()] = value.strip()
    return roadmap
 
 
@tool
def extract_roadmap_tool(summary_text: str) -> dict:
    """
    Extract roadmap details from the summary text.
    Returns a dictionary of roadmap items.
    """
    return extract_roadmap(summary_text)
 
 
def extract_daily_task(summary_text):
    daily = {}
    for line in summary_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            daily[key.strip()] = value.strip()
    return daily
 
 
@tool
def extract_daily_task_tool(summary_text: str) -> dict:
    """
    Extract daily tasks from the summary text.
    Returns a dictionary of daily tasks.
    """
    return extract_daily_task(summary_text)