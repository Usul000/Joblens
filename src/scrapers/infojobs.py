import logging
from datetime import datetime
from typing import List
from bs4 import BeautifulSoup
from .base import BaseScraper, RawJob

logger = logging.getLogger(__name__)

BASE_URL = "https://www.infojobs.net/jobsearch/search-results/list.xhtml?keyword=desarrollador&page={page}"


class InfoJobsScraper(BaseScraper):
    """
    Scraper para InfoJobs (modo web público).
    Para producción se recomienda usar su API oficial:
    https://developer.infojobs.net/
    """

    def fetch_jobs(self, pages: int = 3) -> List[RawJob]:
        jobs = []
        for page in range(1, pages + 1):
            url = BASE_URL.format(page=page)
            logger.info(f"Fetching InfoJobs page {page}: {url}")
            response = self.get(url)
            if not response:
                continue
            soup = BeautifulSoup(response.text, "lxml")
            page_jobs = self._parse_list(soup)
            jobs.extend(page_jobs)
            logger.info(f"  → {len(page_jobs)} ofertas")
        return jobs

    def _parse_list(self, soup: BeautifulSoup) -> List[RawJob]:
        jobs = []
        cards = soup.select("li.ij-OfferCardContent") or soup.select("[class*='offerCard']")

        for card in cards:
            try:
                title_el = card.select_one("h2 a, .ij-OfferCardContent-title a")
                if not title_el:
                    continue

                title = title_el.get_text(strip=True)
                url = title_el.get("href", "")

                company_el = card.select_one(".ij-OfferCardContent-companyName, [class*='company']")
                company = company_el.get_text(strip=True) if company_el else "Desconocida"

                location_el = card.select_one(".ij-OfferCardContent-location, [class*='location']")
                location = location_el.get_text(strip=True) if location_el else "España"

                desc_el = card.select_one(".ij-OfferCardContent-description, p")
                description = desc_el.get_text(strip=True) if desc_el else title

                jobs.append(
                    RawJob(
                        title=title,
                        company=company,
                        location=location,
                        description=description,
                        source="infojobs",
                        url=url,
                        published_at=datetime.utcnow().isoformat(),
                    )
                )
            except Exception as e:
                logger.debug(f"Error parseando oferta InfoJobs: {e}")
                continue

        return jobs
