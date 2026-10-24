from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
from pydantic import BaseModel
from typing import List, Optional

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FYP SyncHub Production API", version="2.4.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProjectSchema(BaseModel):
    title: str
    abstract: Optional[str] = None
    department: Optional[str] = "Department of Computer Science"
    batch_year: Optional[str] = "2026-2027"
    supervisor_name: Optional[str] = "Dr. Supervisor"
    team_members: Optional[str] = "Student Lead, Student 2"

class TaskSchema(BaseModel):
    title: str
    description: Optional[str] = None
    assignee: Optional[str] = None
    priority: Optional[str] = "Medium"
    status: Optional[str] = "todo"
    due_date: Optional[str] = None
    deliverable_link: Optional[str] = None

class WorklogSchema(BaseModel):
    author_name: str
    log_date: str
    week_number: str
    category: str
    title: str
    description: str
    hours_spent: float
    deliverable_link: Optional[str] = None
    blocker_query: Optional[str] = None

class MeetingSchema(BaseModel):
    meeting_date: str
    location: str
    agenda: str
    discussion_summary: str
    action_items: str
    next_meeting_date: Optional[str] = None

@app.get("/")
def root():
    return {"status": "online", "docs": "/docs"}

@app.get("/api/projects")
def list_projects(db: Session = Depends(get_db)):
    return db.query(models.Project).all()

@app.post("/api/projects")
def create_project(data: ProjectSchema, db: Session = Depends(get_db)):
    proj = models.Project(**data.dict())
    db.add(proj)
    db.commit()
    db.refresh(proj)
    return proj

@app.get("/api/projects/{proj_id}/tasks")
def get_tasks(proj_id: int, db: Session = Depends(get_db)):
    return db.query(models.Task).filter(models.Task.project_id == proj_id).all()

@app.post("/api/projects/{proj_id}/tasks")
def create_task(proj_id: int, data: TaskSchema, db: Session = Depends(get_db)):
    t = models.Task(project_id=proj_id, **data.dict())
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

@app.patch("/api/projects/{proj_id}/tasks/{task_id}")
def update_task_status(proj_id: int, task_id: int, status: str, db: Session = Depends(get_db)):
    t = db.query(models.Task).filter(models.Task.id == task_id, models.Task.project_id == proj_id).first()
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    t.status = status
    db.commit()
    db.refresh(t)
    return t

@app.get("/api/projects/{proj_id}/worklogs")
def get_worklogs(proj_id: int, db: Session = Depends(get_db)):
    return db.query(models.Worklog).filter(models.Worklog.project_id == proj_id).order_by(models.Worklog.id.desc()).all()

@app.post("/api/projects/{proj_id}/worklogs")
def create_worklog(proj_id: int, data: WorklogSchema, db: Session = Depends(get_db)):
    w = models.Worklog(project_id=proj_id, **data.dict())
    db.add(w)
    db.commit()
    db.refresh(w)
    return w

@app.put("/api/projects/{proj_id}/worklogs/{log_id}/review")
def review_worklog(proj_id: int, log_id: int, feedback: str, status: str = "Approved", db: Session = Depends(get_db)):
    w = db.query(models.Worklog).filter(models.Worklog.id == log_id, models.Worklog.project_id == proj_id).first()
    if not w:
        raise HTTPException(status_code=404, detail="Log not found")
    w.status = status
    w.supervisor_feedback = feedback
    from datetime import datetime
    w.feedback_date = datetime.utcnow().strftime("%Y-%m-%d")
    db.commit()
    db.refresh(w)
    return w

@app.get("/api/projects/{proj_id}/meetings")
def get_meetings(proj_id: int, db: Session = Depends(get_db)):
    return db.query(models.Meeting).filter(models.Meeting.project_id == proj_id).order_by(models.Meeting.id.desc()).all()

@app.post("/api/projects/{proj_id}/meetings")
def create_meeting(proj_id: int, data: MeetingSchema, db: Session = Depends(get_db)):
    m = models.Meeting(project_id=proj_id, **data.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

@app.put("/api/projects/{proj_id}/meetings/{meeting_id}/sign")
def sign_meeting(proj_id: int, meeting_id: int, db: Session = Depends(get_db)):
    m = db.query(models.Meeting).filter(models.Meeting.id == meeting_id, models.Meeting.project_id == proj_id).first()
    if not m:
        raise HTTPException(status_code=404, detail="Meeting not found")
    m.is_supervisor_signed = True
    db.commit()
    db.refresh(m)
    return m

from fastapi.responses import FileResponse
import os

@app.get("/app", include_in_schema=False)
def serve_frontend():
    if os.path.exists("index.html"):
        return FileResponse("index.html")
    return {"message": "Open fyp-supervisor-hub.html in your browser"}
