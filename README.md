# Resume Matcher AI

An AI-assisted resume and job matching system designed to evaluate candidate profiles against job requirements using skill normalization, hybrid ranking, and explainable matching results.

The project aims to build a reproducible, CPU-friendly recruitment pipeline without relying on paid API keys.

## Tech Stack

- **Python** – Core development
- **FastAPI** – Backend API
- **Pydantic** – Data validation and schemas
- **scikit-learn** – Machine learning and ranking
- **pytest** – Testing

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sbalghari/resume-matcher-ai.git
cd resume-matcher-ai
```

### 2. Set up the environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Run the sample data generator

```bash
python src/matcher/data-gen.py
```

### OR if using `uv` above 3 steps can be done with a single command
```bash
git clone https://github.com/sbalghari/resume-matcher-ai.git && cd resume-matcher-ai && uv run data-gen
```