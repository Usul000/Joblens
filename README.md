# 🔍 JobLens

> Analiza el mercado laboral tech en España automáticamente. Scrapea ofertas de empleo, extrae habilidades demandadas y visualiza tendencias en tiempo real.

![Python](https://img.shields.io/badge/Python-3.11+-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green) ![License](https://img.shields.io/badge/license-MIT-lightgrey)

## ¿Qué hace?

JobLens recopila ofertas de trabajo de portales españoles (Tecnoempleo, InfoJobs), analiza qué tecnologías y habilidades se piden más, y lo expone todo a través de una API REST con un dashboard visual.

**Pensado para desarrolladores que quieren saber qué aprender para conseguir trabajo.**

## Funcionalidades

- 🕷️ Scraping automático de Tecnoempleo e InfoJobs
- 🧠 Extracción de skills con NLP (Python, React, Docker, etc.)
- 📊 Dashboard con estadísticas y tendencias
- ⏰ Actualización semanal automática vía GitHub Actions
- 🐳 Dockerizado para despliegue sencillo
- 🔌 API REST documentada (Swagger UI)

## Stack

| Capa | Tecnología |
|------|-----------|
| Backend | FastAPI + Uvicorn |
| Base de datos | SQLite + SQLAlchemy |
| Scraping | httpx + BeautifulSoup4 |
| Análisis | pandas |
| Frontend | HTML + CSS + JS vanilla |
| CI/CD | GitHub Actions |
| Deploy | Docker + docker-compose |

## Inicio rápido

```bash
# 1. Clonar el repo
git clone https://github.com/tuusuario/joblens.git
cd joblens

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar variables de entorno
cp .env.example .env

# 4. Ejecutar el scraper
python run.py scrape

# 5. Lanzar la API
python run.py serve
```

Abre http://localhost:8000 para ver el dashboard.
Abre http://localhost:8000/docs para la API interactiva.

## Con Docker

```bash
docker-compose up --build
```

## Estructura del proyecto

```
joblens/
├── src/
│   ├── scrapers/        # Scrapers por portal
│   ├── pipeline/        # Extracción y análisis de skills
│   ├── database/        # Modelos y CRUD
│   └── api/             # FastAPI endpoints
├── frontend/            # Dashboard HTML
├── tests/               # Tests unitarios
├── .github/workflows/   # GitHub Actions
├── run.py               # CLI principal
└── docker-compose.yml
```

## API endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/jobs` | Lista de ofertas |
| GET | `/skills` | Skills más demandadas |
| GET | `/stats` | Estadísticas generales |
| POST | `/scrape` | Lanzar scraping manual |

## Contribuir

1. Fork el proyecto
2. Crea una rama: `git checkout -b feature/nueva-fuente`
3. Commit: `git commit -m 'Add: scraper para LinkedIn'`
4. Push y abre un Pull Request

## Licencia

MIT — úsalo como quieras.
