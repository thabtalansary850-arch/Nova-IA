import os, sqlite3
from .config import settings

def _connect():
    folder=os.path.dirname(settings.database_path)
    if folder: os.makedirs(folder,exist_ok=True)
    db=sqlite3.connect(settings.database_path); db.row_factory=sqlite3.Row; return db

def init_db():
    with _connect() as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY AUTOINCREMENT,conversation_id TEXT NOT NULL,role TEXT NOT NULL,content TEXT NOT NULL,created_at DATETIME DEFAULT CURRENT_TIMESTAMP); CREATE INDEX IF NOT EXISTS idx_messages_conversation ON messages(conversation_id,id); CREATE TABLE IF NOT EXISTS skills(id TEXT PRIMARY KEY,name TEXT NOT NULL,description TEXT NOT NULL,instructions TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'pending',created_at DATETIME DEFAULT CURRENT_TIMESTAMP); CREATE TABLE IF NOT EXISTS improvements(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,rationale TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'proposed',created_at DATETIME DEFAULT CURRENT_TIMESTAMP);''')
def save_message(cid,role,content):
    with _connect() as db: db.execute('INSERT INTO messages(conversation_id,role,content) VALUES(?,?,?)',(cid,role,content))
def get_history(cid,limit=20):
    with _connect() as db: rows=db.execute('SELECT role,content,created_at FROM messages WHERE conversation_id=? ORDER BY id DESC LIMIT ?',(cid,limit)).fetchall()
    return [dict(r) for r in reversed(rows)]
def list_skills():
    with _connect() as db: return [dict(r) for r in db.execute('SELECT id,name,description,status,created_at FROM skills ORDER BY created_at DESC')]
def propose_skill(i,n,d,ins):
    with _connect() as db: db.execute("INSERT OR REPLACE INTO skills(id,name,description,instructions,status) VALUES(?,?,?,?, 'pending')",(i,n,d,ins))
def set_skill_status(i,status):
    with _connect() as db: return db.execute('UPDATE skills SET status=? WHERE id=?',(status,i)).rowcount
def get_approved_skills():
    with _connect() as db: return [dict(r) for r in db.execute("SELECT id,name,description,instructions FROM skills WHERE status='approved'")]
def add_improvement(t,r):
    with _connect() as db: return db.execute('INSERT INTO improvements(title,rationale) VALUES(?,?)',(t,r)).lastrowid
def list_improvements():
    with _connect() as db: return [dict(r) for r in db.execute('SELECT * FROM improvements ORDER BY id DESC LIMIT 50')]
