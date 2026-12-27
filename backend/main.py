import asyncio, json, os, threading, uuid
from datetime import datetime
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response, StreamingResponse
from fpdf import FPDF
from markdown import markdown
from pydantic import BaseModel, Field
import db, agents

load_dotenv(Path(__file__).with_name(".env"))
db.init()
app = FastAPI(title="LUMORA AI")

class Req(BaseModel):
    query: str = Field(min_length=5, max_length=500)
    category: str = Field("General", max_length=40)
    depth: Literal["quick", "standard", "deep"] = "standard"
    time_range: Literal["day", "week", "month", "year", "all"] = "month"
    provider: Literal["groq", "openai"] = "groq"
    model: str = Field(min_length=2, max_length=80, pattern=r"^[\w./:-]+$")

def get(rid):
    rows = db.q("SELECT * FROM research WHERE id=?", rid)
    if not rows: raise HTTPException(404, "Research not found")
    return {**rows[0], "events": json.loads(rows[0]["events"])}

def work(rid, req):
    try:
        report = agents.run(rid, req)
        db.q("UPDATE research SET report=?, status='completed' WHERE id=?", report, rid)
    except Exception:
        db.q("UPDATE research SET status='failed' WHERE id=?", rid)

@app.get("/")
def home(): return FileResponse(Path(__file__).parent.parent / "frontend" / "index.html")

@app.get("/api/health")
def health(): return {"ok": True, "keys": {k: bool(os.getenv(f"{k.upper()}_API_KEY")) for k in ("tavily", "groq", "openai")}}

@app.post("/api/research/start")
def start(req: Req):
    missing = [k for k in ("TAVILY_API_KEY", f"{req.provider.upper()}_API_KEY") if not os.getenv(k)]
    if missing: raise HTTPException(400, f"Add {', '.join(missing)} to backend/.env and restart")
    rid = uuid.uuid4().hex
    db.q("INSERT INTO research(id,query,category,created,status) VALUES(?,?,?,?,'running')",
         rid, req.query, req.category, datetime.now().isoformat(timespec="minutes"))
    threading.Thread(target=work, args=(rid, req), daemon=True).start()
    return {"id": rid}

@app.get("/api/research/history")
def history():
    return db.q("SELECT id,query,category,created,status,saved,substr(report,instr(report,'## Executive Summary')+21,180) summary FROM research ORDER BY created DESC")

@app.get("/api/research/{rid}/status")
def status(rid: str):
    r = get(rid); return {"status": r["status"], "events": r["events"]}

@app.get("/api/research/{rid}/stream")
async def stream(rid: str):
    get(rid)
    async def gen():
        while True:
            try: data = status(rid)
            except HTTPException: return
            yield f"data: {json.dumps(data)}\n\n"
            if data["status"] != "running": return
            await asyncio.sleep(1)
    return StreamingResponse(gen(), media_type="text/event-stream")

@app.get("/api/research/{rid}/report")
def report(rid: str):
    r = get(rid)
    if not r["report"]: raise HTTPException(409, "Report is not ready")
    return r

@app.post("/api/research/{rid}/save")
def save(rid: str):
    get(rid); db.q("UPDATE research SET saved=1-saved WHERE id=?", rid); return {"saved": get(rid)["saved"]}

@app.get("/api/research/{rid}/export/{kind}")
def export(rid: str, kind: Literal["md", "pdf"]):
    text = report(rid)["report"]
    if kind == "md":
        body, mime = text.encode(), "text/markdown"
    else:
        # Core PDF fonts are Latin-1 only
        for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "₹": "Rs ", "€": "EUR "}.items():
            text = text.replace(a, b)
        pdf = FPDF(); pdf.add_page(); pdf.set_font("Helvetica", size=11)
        pdf.write_html(markdown(text.replace("<", "&lt;").encode("latin-1", "replace").decode("latin-1")))
        body, mime = bytes(pdf.output()), "application/pdf"
    return Response(body, media_type=mime, headers={"Content-Disposition": f"attachment; filename=lumora-brief.{kind}"})

@app.delete("/api/research/{rid}")
def delete(rid: str):
    get(rid); db.q("DELETE FROM research WHERE id=?", rid); return {"deleted": rid}
