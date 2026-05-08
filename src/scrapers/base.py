import time
import logging
import httpx
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Optional

logger = logging.getLogger(__name__)


@dataclass
class RawJob:
    title: str
    company: str
    location: str
    description: str
    source: str
    url: str
    published_at: str
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: List[str] = field(default_factory=list)


class BaseScraper(ABC):
    def __init__(self, delay: float = 1.5):
        self.delay = delay
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        }

    def get(self, url: str) -> Optional[httpx.Response]:
        try:
            with httpx.Client(headers=self.headers, timeout=15, follow_redirects=True) as client:
                response = client.get(url)
                response.raise_for_status()
                time.sleep(self.delay)
                return response
        except httpx.HTTPError as e:
            logger.warning(f"Error al obtener {url}: {e}")
            return None

    @abstractmethod
    def fetch_jobs(self, pages: int = 3) -> List[RawJob]:
        """Devuelve lista de ofertas scrapeadas."""
        ...
