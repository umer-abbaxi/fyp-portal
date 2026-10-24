from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Float, Boolean
from datetime import datetime
from database import Base

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    abstract = Column(Text, nullable=True)
    department = Column(String(255), default="Department of Computer Science")
    batch_year = Column(String(50), default="2026-2027")
    supervisor_name = Column(String(255), default="Dr. Supervisor")
    team_members = Column(String(500), default="Student Lead, Student 2")
    created_at = Column(DateTime, default=datetime.utcnow)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    assignee = Column(String(255), nullable=True)
    priority = Column(String(50), default="Medium")
    status = Column(String(50), default="todo")
    due_date = Column(String(50), nullable=True)
    deliverable_link = Column(String(1000), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Worklog(Base):
    __tablename__ = "worklogs"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    author_name = Column(String(255), nullable=False)
    log_date = Column(String(50), nullable=False)
    week_number = Column(String(50), nullable=False)
    category = Column(String(100), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    hours_spent = Column(Float, default=1.0)
    deliverable_link = Column(String(1000), nullable=True)
    blocker_query = Column(Text, nullable=True)
    status = Column(String(50), default="Pending Review")
    supervisor_feedback = Column(Text, nullable=True)
    feedback_date = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Meeting(Base):
    __tablename__ = "meetings"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    meeting_date = Column(String(100), nullable=False)
    location = Column(String(255), default="Supervisor Office")
    agenda = Column(String(500), nullable=False)
    discussion_summary = Column(Text, nullable=False)
    action_items = Column(Text, nullable=False)
    next_meeting_date = Column(String(100), nullable=True)
    is_supervisor_signed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
