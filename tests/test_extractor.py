import pytest
from src.pipeline.extractor import SkillExtractor


@pytest.fixture
def extractor():
    return SkillExtractor()


def test_detects_python(extractor):
    skills = extractor.extract("Buscamos desarrollador Python con Django y PostgreSQL")
    assert "Python" in skills
    assert "Django" in skills
    assert "PostgreSQL" in skills


def test_detects_react(extractor):
    skills = extractor.extract("Se requiere experiencia con React y TypeScript")
    assert "React" in skills
    assert "TypeScript" in skills


def test_detects_docker(extractor):
    skills = extractor.extract("Despliegue con Docker y Kubernetes en AWS")
    assert "Docker" in skills
    assert "Kubernetes" in skills
    assert "AWS" in skills


def test_case_insensitive(extractor):
    skills = extractor.extract("Experiencia en PYTHON y javascript")
    assert "Python" in skills
    assert "JavaScript" in skills


def test_no_false_positives(extractor):
    skills = extractor.extract("Se requiere buena comunicación y trabajo en equipo")
    assert skills == []


def test_multiple_skills(extractor):
    desc = "Full stack developer: React, Node.js, MongoDB, Docker, AWS, Git, Scrum"
    skills = extractor.extract(desc)
    assert len(skills) >= 5
