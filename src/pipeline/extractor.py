import re
from typing import List

# Catálogo de skills técnicas que se buscan en las descripciones
SKILL_PATTERNS: dict[str, List[str]] = {
    # Lenguajes
    "Python": [r"\bpython\b"],
    "JavaScript": [r"\bjavascript\b", r"\bjs\b"],
    "TypeScript": [r"\btypescript\b", r"\bts\b"],
    "Java": [r"\bjava\b(?!script)"],
    "Kotlin": [r"\bkotlin\b"],
    "Go": [r"\bgolang\b", r"\b go\b"],
    "Rust": [r"\brust\b"],
    "PHP": [r"\bphp\b"],
    "C#": [r"\bc#\b", r"\bcsharp\b"],
    "C++": [r"\bc\+\+\b"],
    "Swift": [r"\bswift\b"],
    "Ruby": [r"\bruby\b"],
    "Scala": [r"\bscala\b"],
    # Frontend
    "React": [r"\breact\b", r"\breactjs\b"],
    "Vue": [r"\bvue\.?js\b", r"\bvuejs\b"],
    "Angular": [r"\bangular\b"],
    "Svelte": [r"\bsvelte\b"],
    "Next.js": [r"\bnext\.?js\b"],
    "HTML": [r"\bhtml5?\b"],
    "CSS": [r"\bcss3?\b", r"\bsass\b", r"\bscss\b"],
    "Tailwind": [r"\btailwind\b"],
    # Backend / Frameworks
    "FastAPI": [r"\bfastapi\b"],
    "Django": [r"\bdjango\b"],
    "Flask": [r"\bflask\b"],
    "Spring": [r"\bspring\b"],
    "Node.js": [r"\bnode\.?js\b"],
    "Express": [r"\bexpress\.?js\b"],
    "Laravel": [r"\blaravel\b"],
    # Bases de datos
    "PostgreSQL": [r"\bpostgres(?:ql)?\b"],
    "MySQL": [r"\bmysql\b"],
    "MongoDB": [r"\bmongodb\b", r"\bmongo\b"],
    "Redis": [r"\bredis\b"],
    "SQLite": [r"\bsqlite\b"],
    "Elasticsearch": [r"\belastic(?:search)?\b"],
    # Cloud / DevOps
    "Docker": [r"\bdocker\b"],
    "Kubernetes": [r"\bkubernetes\b", r"\bk8s\b"],
    "AWS": [r"\baws\b", r"\bamazon web services\b"],
    "GCP": [r"\bgcp\b", r"\bgoogle cloud\b"],
    "Azure": [r"\bazure\b"],
    "Terraform": [r"\bterraform\b"],
    "CI/CD": [r"\bci/cd\b", r"\bgithub actions\b", r"\bjenkins\b", r"\bgitlab ci\b"],
    "Linux": [r"\blinux\b", r"\bubuntu\b", r"\bdebian\b"],
    # IA / Data
    "Machine Learning": [r"\bmachine learning\b", r"\bml\b"],
    "Deep Learning": [r"\bdeep learning\b"],
    "LLM": [r"\bllm\b", r"\bgpt\b", r"\bopenai\b"],
    "Pandas": [r"\bpandas\b"],
    "Spark": [r"\bapache spark\b", r"\bpyspark\b"],
    # Herramientas / Metodología
    "Git": [r"\bgit\b"],
    "Agile/Scrum": [r"\bagile\b", r"\bscrum\b"],
    "REST API": [r"\brest\b", r"\brestful\b"],
    "GraphQL": [r"\bgraphql\b"],
    "Microservices": [r"\bmicroservices?\b", r"\bmicroservicios?\b"],
}


class SkillExtractor:
    def __init__(self):
        self._compiled = {
            skill: [re.compile(p, re.IGNORECASE) for p in patterns]
            for skill, patterns in SKILL_PATTERNS.items()
        }

    def extract(self, text: str) -> List[str]:
        """Extrae skills de un texto de descripción de oferta."""
        found = []
        for skill, patterns in self._compiled.items():
            if any(p.search(text) for p in patterns):
                found.append(skill)
        return found
