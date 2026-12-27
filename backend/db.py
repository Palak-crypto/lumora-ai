import json, sqlite3
from pathlib import Path

PATH = Path(__file__).with_name("lumora.db")

def q(sql, *args):
    con = sqlite3.connect(PATH, timeout=30)
    con.row_factory = sqlite3.Row
    try:
        with con:
            return [dict(r) for r in con.execute(sql, args).fetchall()]
    finally:
        con.close()

def init():
    q("""CREATE TABLE IF NOT EXISTS research(id TEXT PRIMARY KEY, query TEXT, category TEXT,
         created TEXT, status TEXT, events TEXT DEFAULT '[]', report TEXT, saved INTEGER DEFAULT 0)""")
    q("UPDATE research SET status='failed' WHERE status='running'")  # interrupted by restart

def add_event(rid, agent, status, message):
    q("UPDATE research SET events=json_insert(events,'$[#]',json(?)) WHERE id=?",
      json.dumps({"agent": agent, "status": status, "message": message}), rid)
