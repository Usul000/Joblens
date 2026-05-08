import click
import uvicorn
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


@click.group()
def cli():
    """JobLens — Analiza el mercado laboral tech en España."""
    pass


@cli.command()
def serve():
    """Lanza la API REST."""
    from src.config import settings
    from src.database.models import init_db

    logger.info("Inicializando base de datos...")
    init_db()
    logger.info(f"Arrancando servidor en http://{settings.API_HOST}:{settings.API_PORT}")
    uvicorn.run(
        "src.api.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
    )


@cli.command()
@click.option("--source", default="all", help="Fuente: all | tecnoempleo | infojobs")
def scrape(source):
    """Ejecuta el scraper y guarda ofertas en la base de datos."""
    from src.database.models import init_db
    from src.database.crud import save_jobs
    from src.scrapers.tecnoempleo import TecnoempleoScraper
    from src.pipeline.extractor import SkillExtractor
    from src.pipeline.analyzer import JobAnalyzer

    logger.info("Inicializando base de datos...")
    init_db()

    scrapers = []
    if source in ("all", "tecnoempleo"):
        scrapers.append(TecnoempleoScraper())

    extractor = SkillExtractor()
    analyzer = JobAnalyzer()
    all_jobs = []

    for scraper in scrapers:
        logger.info(f"Scrapeando {scraper.__class__.__name__}...")
        jobs = scraper.fetch_jobs()
        for job in jobs:
            job.skills = extractor.extract(job.description)
        all_jobs.extend(jobs)

    logger.info(f"Total ofertas obtenidas: {len(all_jobs)}")
    saved = save_jobs(all_jobs)
    logger.info(f"Ofertas nuevas guardadas: {saved}")

    report = analyzer.summary(all_jobs)
    logger.info(f"Top skills: {report['top_skills'][:5]}")


if __name__ == "__main__":
    cli()
