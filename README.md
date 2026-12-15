# Geo Exploration AI

An AI platform for **geological and mining exploration**. It combines **seismic, geophysical, satellite and text data**, builds a **predictive 3D model of the subsurface**, and picks the **best drilling sites** under a budget.

[![Try it in your browser](https://img.shields.io/badge/Live%20demo-GitHub%20Pages-2ea44f?logo=githubpages&logoColor=white)](https://ghostland-dev.github.io/geo-exploration-ai/)
[![Showcase](https://img.shields.io/badge/All%20projects-GitHub%20Pages-blue)](https://ghostland-dev.github.io/opencv-projects/)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)
[![Author](https://img.shields.io/badge/Author-Ismail%20Mouyahada-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)

---

## Try it

**In your browser:** [ghostland-dev.github.io/geo-exploration-ai](https://ghostland-dev.github.io/geo-exploration-ai/) runs this Streamlit app with [stlite](https://github.com/whitphx/stlite) (Python compiled to WebAssembly). The first load takes 20–60 s.

**Exploration mission.** The app is a guided mission: find where to drill on the (fictional) Northern Ridge prospect in 8 steps. Read the seismic survey, process magnetic and gravity maps, scan satellite imagery, mine the field report, fuse the data, build the 3D model, plan the wells and present the report. Each step earns XP and moves you from *Intern* to *Chief geologist*; the sidebar checklist takes you to the next step. Sample data is one click away (**Use the sample survey**, **Load the sample field report**). On the GitHub Pages demo, XP and badges are shared with the other demos ([`src/utils/mission.py`](src/utils/mission.py)).

Every page runs on **synthetic data**, so you can click through every step without uploading anything:

| Page | What you can do |
|---|---|
| Home | Overview, key metrics, workflow diagram |
| Multimodal Analysis | Seismic trace attributes, magnetic and gravity anomaly maps, NDVI / iron-oxide satellite indices, geological text analysis, multimodal fusion |
| 3D Modeling | Build a 3D grid of geological units, slice it along X/Y/Z |
| Drilling Optimization | Choose the number of wells, budget and method (genetic algorithm, K-means, random sampling) and see the optimal locations and costs |
| Reports | Multimodal, 3D, drilling and global reports |

**Locally, demo only (fast):**

```bash
git clone https://github.com/ghostland-dev/geo-exploration-ai.git
cd geo-exploration-ai
pip install -r requirements-demo.txt
streamlit run app.py              # http://localhost:8501

# or in Docker
docker build -f Dockerfile.demo -t geo-demo . && docker run -p 7860:7860 geo-demo
```

**Full stack** (FastAPI + React + PostgreSQL + Redis + Nginx + Prometheus/Grafana):

```bash
cp .env.example .env              # then edit the secrets
docker compose up --build
# API:     http://localhost:8000/docs
# React:   http://localhost:3000
# Grafana: http://localhost:3001
```

**Full Python environment** (all the analysis engines):

```bash
pip install -r requirements.txt   # torch, transformers, obspy, segyio, rasterio, pyvista, opencv…
python -m spacy download en_core_web_sm
uvicorn backend.main:app --reload # API on http://localhost:8000
```

## Analysis engines (`src/`)

| Module | Data | Techniques |
|---|---|---|
| `multimodal_analysis/seismic_analyzer.py` | SEG-Y / MiniSEED | `segyio`, `obspy`, filtering, RMS envelope, instantaneous frequency, coherence |
| `multimodal_analysis/geophysical_analyzer.py` | Magnetic, gravity, EM, resistivity grids | Interpolation, Gaussian filtering, anomaly detection |
| `multimodal_analysis/satellite_analyzer.py` | Landsat, Sentinel… (GeoTIFF) | `rasterio`, spectral indices (NDVI, NDWI, iron oxide, clay), Sobel edges and **OpenCV Hough lines** to find lineaments |
| `multimodal_analysis/text_analyzer.py` | Geological reports | Sentence-Transformers embeddings, spaCy NER, geological and mineral term extraction |
| `multimodal_analysis/multimodal_fusion.py` | All of the above | Feature fusion (ensemble, neural network, hierarchical), PCA, clustering, random forests |
| `modeling_3d/subsurface_modeler.py` | Fused features | 3D grids with RBF interpolation and Gaussian processes, deposit prediction |
| `modeling_3d/drilling_optimizer.py` | 3D model | Cost model, location scoring, genetic algorithm (`differential_evolution`), K-means, risk analysis |

Around them: `auth/` (JWT, roles and permissions), `database/` (SQLAlchemy models, migrations, seed data), `backend/main.py` (FastAPI, 15 endpoints), `frontend/` (React + TypeScript + MUI), `tests/` (pytest), `notebooks/` (examples) and `scripts/` (setup, deploy, backup, monitoring).

> The Streamlit demo draws its charts from synthetic data, so it can run on a free CPU instance without the heavy ML stack. Use the FastAPI backend to run the engines on real files.

## API (FastAPI)

Interactive docs at `/docs` once the backend is running.

| Method | Endpoint |
|---|---|
| `GET` | `/health` |
| `POST` | `/api/seismic/analyze`, `/api/geophysical/analyze`, `/api/satellite/analyze`, `/api/text/analyze` |
| `POST` | `/api/multimodal/fusion` |
| `POST` | `/api/3d/create-model`, `/api/3d/predict-deposits` |
| `POST` | `/api/drilling/optimize` |
| `GET` | `/api/drilling/recommendations`, `/api/reports/multimodal`, `/api/reports/3d`, `/api/reports/drilling` |

## Tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```

## Project structure

```
app.py                     Streamlit entry point
src/visualization/         Streamlit UI
src/utils/mission.py       Exploration mission: steps, XP, ranks, badges
site/                      GitHub Pages demo (stlite) + shared XP kit
src/multimodal_analysis/   Seismic, geophysical, satellite, text, fusion
src/modeling_3d/           3D subsurface model, drilling optimizer
src/auth/, src/database/   Security and persistence
backend/main.py            FastAPI REST API
frontend/                  React + TypeScript UI
docker-compose.yml         Full stack
scripts/                   setup / deploy / backup / monitor
notebooks/                 Example notebooks
docs/fr/                   Original notes in French
Dockerfile.demo            Light container: Streamlit demo only
```

## Deployment

`.github/workflows/pages.yml` publishes the stlite demo (`site/` + the Streamlit sources) to GitHub Pages on every push to `main`. `Dockerfile.demo` runs the same Streamlit app on any Docker host.

## Tech stack

Python · Streamlit · Plotly · FastAPI · PyTorch · Transformers / Sentence-Transformers · spaCy · scikit-learn · SciPy · OpenCV · scikit-image · rasterio · ObsPy · segyio · PyVista · PostgreSQL · Redis · React · TypeScript · Docker

## License

[MIT](LICENSE)

---

## Author

**Ismail Mouyahada**, software engineer and DevOps engineer: CI/CD, Kubernetes, cloud platforms and open-source security tools. Open to DevOps, platform engineering and software roles.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ismail--mouyahada-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)
[![GitHub](https://img.shields.io/badge/GitHub-ghostland--dev-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ghostland-dev)
[![Website](https://img.shields.io/badge/Website-ismail--mouyahada.com-111111?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.ismail-mouyahada.com)
