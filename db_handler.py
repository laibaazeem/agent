import os, json, sqlite3
from history import get_user_folder
from tools import extract_user_info_tool


def get_user_db_path(username):
    folder = get_user_folder(username)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "personal_info.db")


def init_db(username):
    db_path = get_user_db_path(username)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS personal_info (
            username TEXT PRIMARY KEY,
            data TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_personal_info(content, username):
    """Save/update personal info in per-user DB"""
    init_db(username)
    db_path = get_user_db_path(username)
    extracted = extract_user_info_tool(content)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Load existing
    cur.execute("SELECT data FROM personal_info WHERE username=?", (username,))
    row = cur.fetchone()
    existing = json.loads(row[0]) if row else {}

    # Update + save
    existing.update(extracted)
    cur.execute("""
        INSERT INTO personal_info (username, data)
        VALUES (?, ?)
        ON CONFLICT(username) DO UPDATE SET data=excluded.data
    """, (username, json.dumps(existing, ensure_ascii=False)))

    conn.commit()
    conn.close()


def load_personal_info(username):
    """Load personal info from per-user DB"""
    init_db(username)
    db_path = get_user_db_path(username)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT data FROM personal_info WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()
    return json.loads(row[0]) if row else {}