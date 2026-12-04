# BRIDGE Lab Portfolio (Python + AI)

I am building this repo to learn Python for research and to build an AI interviewer for surveys, inspired by Chopra & Haaland, "Conducting qualitative interviews with AI". It grows day by day: from simulated study data and its analysis, to LLM pipelines, to a working AI interviewer embedded in a survey experiment.

## What this repo shows
- Python for research data: simulating, cleaning and analysing study data (coming from R/tidyverse)
- LLM pipelines: classifying open-text survey answers and checking accuracy against hand coding
- AI interviewing: a chatbot interviewer embedded in Qualtrics, with randomised treatment arms

## Folders
- `01_python_basics/` – Python fundamentals for research data, written while moving from R
- `02_llm_pipeline/` – classify open-text answers with an LLM, with cost logging and caching (coming soon)
- `03_ai_interviewer/` – a FastAPI interviewer deployed and connected to Qualtrics and Prolific (coming soon)

## Running it
Requires [uv](https://docs.astral.sh/uv/): run `uv sync`, then `uv run 01_python_basics/hello.py`
