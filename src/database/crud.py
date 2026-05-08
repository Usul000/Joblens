import logging
from typing import List, Optional
from sqlalchemy import func
from src.database.models import Job, get_session
from src.scrapers.base import RawJob

logger = logging.getLogger(__name__)


def save_jobs(raw_jobs: List[RawJob]) -> int:
    """Guarda ofertas nuevas en la BD. Devuelve cuántas se insertaron."""
    session = get_session()
    saved = 0
    try:
        for raw in raw_jobs:
            exists = session.query(Job).filter(Job.url == raw.url).first()
            if exists:
                continue
            job = Job(
                title=raw.title,
                company=raw.company,
                location=raw.location,
                description=raw.description,
                salary_min=raw.salary_min,
                salary_max=raw.salary_max,
                source=raw.source,
                url=raw.url,
                published_at=raw.published_at,
            )
            job.skills = raw.skills
            session.add(job)
            saved += 1
        session.commit()
    except Exception as e:
        session.rollback()
        logger.error(f"Error guardando ofertas: {e}")
    finally:
        session.close()
    return saved


def get_jobs(
    limit: int = 50,
    offset: int = 0,
    source: Optional[str] = None,
    location: Optional[str] = None,
) -> List[Job]:
    session = get_session()
    try:
        q = session.query(Job)
        if source:
            q = q.filter(Job.source == source)
        if location:
            q = q.filter(Job.location.ilike(f"%{location}%"))
        return q.order_by(Job.created_at.desc()).offset(offset).limit(limit).all()
    finally:
        session.close()


def get_skill_counts() -> List[dict]:
    """Devuelve conteo de cada skill en todas las ofertas."""
    import json
    session = get_session()
    try:
        jobs = session.query(Job.skills_json).all()
        from collections import Counter
        counter = Counter()
        for (skills_json,) in jobs:
            try:
                skills = json.loads(skills_json or "[]")
                counter.update(skills)
            except Exception:
                pass
        return [{"skill": k, "count": v} for k, v in counter.most_common(30)]
    finally:
        session.close()


def get_stats() -> dict:
    session = get_session()
    try:
        total = session.query(func.count(Job.id)).scalar()
        by_source = (
            session.query(Job.source, func.count(Job.id))
            .group_by(Job.source)
            .all()
        )
        return {
            "total_jobs": total,
            "by_source": {src: cnt for src, cnt in by_source},
        }
    finally:
        session.close()
