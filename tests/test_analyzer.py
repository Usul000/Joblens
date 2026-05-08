import pytest
from src.pipeline.analyzer import JobAnalyzer
from src.scrapers.base import RawJob


def make_job(title, skills, location="Madrid"):
    j = RawJob(title=title, company="ACME", location=location,
               description="", source="test", url=f"http://x.com/{title}",
               published_at="2026-01-01")
    j.skills = skills
    return j


@pytest.fixture
def analyzer():
    return JobAnalyzer()


def test_summary_empty(analyzer):
    result = analyzer.summary([])
    assert result["total"] == 0


def test_summary_counts(analyzer):
    jobs = [
        make_job("Dev1", ["Python", "Docker"]),
        make_job("Dev2", ["Python", "React"]),
        make_job("Dev3", ["React", "Docker"]),
    ]
    result = analyzer.summary(jobs)
    assert result["total"] == 3
    top = dict(result["top_skills"])
    assert top["Python"] == 2
    assert top["Docker"] == 2
    assert top["React"] == 2


def test_skills_by_location(analyzer):
    jobs = [
        make_job("Dev1", ["Python"], location="Madrid"),
        make_job("Dev2", ["React"], location="Barcelona"),
        make_job("Dev3", ["Python"], location="Madrid"),
    ]
    result = analyzer.skills_by_location(jobs)
    assert "Madrid" in result
    assert result["Madrid"][0][0] == "Python"
