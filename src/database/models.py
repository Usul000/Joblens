import json
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import DeclarativeBase, Session
from src.config import settings

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})


class Base(DeclarativeBase):
    pass


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    company = Column(String(255))
    location = Column(String(255))
    description = Column(Text)
    skills_json = Column(Text, default="[]")  # Lista de skills serializada en JSON
    salary_min = Column(Integer, nullable=True)
    salary_max = Column(Integer, nullable=True)
    source = Column(String(100))
    url = Column(String(512), unique=True)
    published_at = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

    @property
    def skills(self):
        try:
            return json.loads(self.skills_json or "[]")
        except Exception:
            return []

    @skills.setter
    def skills(self, value):
        self.skills_json = json.dumps(value)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_session() -> Session:
    return Session(engine)
