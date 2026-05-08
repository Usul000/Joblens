from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from typing import Optional
import os

from src.database.models import init_db
from src.database import crud

app = FastAPI(
    title="JobLens API",
    description="Analiza el mercado laboral tech en España",
    version="1.0.0",
)

# Servir el frontend estático
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "../../frontend")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/", include_in_schema=False)
def index():
    index_file = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"message": "JobLens API — visita /docs"}


@app.get("/jobs", tags=["Ofertas"])
def list_jobs(
    limit: int = Query(50, le=200),
    offset: int = 0,
    source: Optional[str] = None,
    location: Optional[str] = None,
):
    """Lista de ofertas de empleo scrapeadas."""
    jobs = crud.get_jobs(limit=limit, offset=offset, source=source, location=location)
    return [
        {
            "id": j.id,
            "title": j.title,
            "company": j.company,
            "location": j.location,
            "skills": j.skills,
            "source": j.source,
            "url": j.url,
            "published_at": j.published_at,
        }
        for j in jobs
    ]


@app.get("/skills", tags=["Análisis"])
def top_skills():
    """Las skills más demandadas en el mercado."""
    return crud.get_skill_counts()


@app.get("/stats", tags=["Análisis"])
def stats():
    """Estadísticas generales de la base de datos."""
    return crud.get_stats()


@app.post("/scrape", tags=["Administración"])
def run_scrape(source: str = "all"):
    """Lanza el scraper manualmente."""
    from src.scrapers.tecnoempleo import TecnoempleoScraper
    from src.pipeline.extractor import SkillExtractor

    scrapers = []
    if source in ("all", "tecnoempleo"):
        scrapers.append(TecnoempleoScraper())

    extractor = SkillExtractor()
    all_jobs = []

    for scraper in scrapers:
        jobs = scraper.fetch_jobs(pages=2)
        for job in jobs:
            job.skills = extractor.extract(job.description)
        all_jobs.extend(jobs)

    saved = crud.save_jobs(all_jobs)
    return {"scraped": len(all_jobs), "saved": saved}
