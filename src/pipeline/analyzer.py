from collections import Counter
from typing import List, Dict, Any
from src.scrapers.base import RawJob


class JobAnalyzer:
    """Genera estadísticas y resúmenes a partir de una lista de ofertas."""

    def summary(self, jobs: List[RawJob]) -> Dict[str, Any]:
        if not jobs:
            return {"total": 0, "top_skills": [], "top_locations": [], "top_companies": []}

        all_skills = [skill for job in jobs for skill in job.skills]
        skill_counts = Counter(all_skills)

        location_counts = Counter(job.location for job in jobs)
        company_counts = Counter(job.company for job in jobs)

        return {
            "total": len(jobs),
            "top_skills": skill_counts.most_common(20),
            "top_locations": location_counts.most_common(10),
            "top_companies": company_counts.most_common(10),
            "sources": Counter(job.source for job in jobs),
        }

    def skills_by_location(self, jobs: List[RawJob]) -> Dict[str, List]:
        result: Dict[str, Counter] = {}
        for job in jobs:
            loc = job.location
            if loc not in result:
                result[loc] = Counter()
            result[loc].update(job.skills)
        return {loc: counter.most_common(10) for loc, counter in result.items()}
