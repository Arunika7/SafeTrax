# SafeTrax — Multi-Modal AI System for Road Hazard Detection and Risk Assessment

**Tagline:** *Detect. Assess. Protect.*

SafeTrax detects three community-level road hazards (**potholes**, **road cracks**, and **waterlogging**) using a fine-tuned **YOLO11s** object detector combined with **Open-Meteo** weather observations and **GeoPandas** geospatial context. It compares **Feature-Level Attention Fusion** and **Decision-Level Ensemble Fusion** across 4 ablation configurations to classify hazard risk (**Low / Medium / High**), recommend maintenance actions, and display records on an interactive **React + Leaflet + Plotly** dashboard backed by **FastAPI** and **SQLite**.

## Project Structure

- `configs/` — YAML configuration files for paths, datasets, YOLO training, and fusion models
- `data/` — Raw datasets (untouched), interim files, processed YOLO splits, and verified multimodal metadata
- `src/` — Modular Python pipelines (`dataset`, `training`, `inference`, `weather`, `geospatial`, `fusion`, `risk`, `evaluation`, `utils`)
- `backend/` — FastAPI REST API, SQLite persistence, and inference orchestration service
- `frontend/` — React + Vite + Tailwind CSS + Plotly + Leaflet web dashboard
- `notebooks/` — Exploratory analysis and Google Colab YOLO11s training notebooks
- `models/` — Saved YOLO checkpoints, fusion weights, and feature scalers
- `results/` — Experiment logs, ablation tables, confusion matrices, and latency benchmarks
- `tests/` — Pytest unit and API integration tests

## Quick Start (Local Development)

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Run unit tests
pytest tests/
```
