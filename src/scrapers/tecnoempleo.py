import logging
from datetime import datetime
from typing import List
from bs4 import BeautifulSoup
from .base import BaseScraper, RawJob

logger = logging.getLogger(__name__)

BASE_URL = "https://www.tecnoempleo.com/ofertas-trabajo/?te=1&pg={page}"
DETAIL_BASE = "https://www.tecnoempleo.com"


class TecnoempleoScraper(BaseScraper):
    """Scraper para tecnoempleo.com"""

    def fetch_jobs(self, pages: int = 3) -> List[RawJob]:
        jobs = []
        for page in range(1, pages + 1):
            url = BASE_URL.format(page=page)
            logger.info(f"Fetching page {page}: {url}")
            response = self.get(url)
            if not response:
                continue
            soup = BeautifulSoup(response.text, "lxml")
            page_jobs = self._parse_list(soup)
            jobs.extend(page_jobs)
            logger.info(f"  → {len(page_jobs)} ofertas en página {page}")
        return jobs

    def _parse_list(self, soup: BeautifulSoup) -> List[RawJob]:
        jobs = []
        cards = soup.select("div.p-3.border.rounded.mb-3") or soup.select("article")

        for card in cards:
            try:
                title_el = card.select_one("h2 a, h3 a, .title a")
                if not title_el:
                    continue

                title = title_el.get_text(strip=True)
                href = title_el.get("href", "")
                url = href if href.startswith("http") else DETAIL_BASE + href

                company_el = card.select_one(".text-primary, .empresa, .company")
                company = company_el.get_text(strip=True) if company_el else "Desconocida"

                location_el = card.select_one(".location, .provincia, [class*='location']")
                location = location_el.get_text(strip=True) if location_el else "España"

                description_el = card.select_one("p, .description, .descripcion")
                description = description_el.get_text(strip=True) if description_el else title

                jobs.append(
                    RawJob(
                        title=title,
                        company=company,
                        location=location,
                        description=description,
                        source="tecnoempleo",
                        url=url,
                        published_at=datetime.utcnow().isoformat(),
                    )
                )
            except Exception as e:
                logger.debug(f"Error parseando card: {e}")
                continue

        return jobs
