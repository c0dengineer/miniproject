# Marathi to English Education Translation Dashboard

A Python project for comparing Marathi-to-English translations of Maharashtra education and scholarship documents. It combines a retrieval-augmented translation pipeline, baseline and reference data, evaluation tools, and a local web dashboard for reviewing results.

## Features

- Compare translation outputs against reference translations.
- Use prepared retrieval data to provide context for translation.
- Review translations, retrieval decisions, and evaluation metrics in a browser dashboard.
- Rate translation results and save ratings with each dashboard run.
- Run a mock-backed pipeline demo without API credentials.
- Optionally use a local Ollama model for the dashboard’s Translation Copilot.

## Project structure

```text
├── dashboard/              Local dashboard server and web interface
├── examples/               Runnable pipeline demo
├── handoffs/               Prepared baseline, reference, and retrieval data
├── source/                 Marathi source documents
├── stubs/                  Lightweight stand-ins for pipeline components
├── tests/                  Project checks
├── translation_pipeline/   Retrieval, generation, orchestration, and evaluation
├── interfaces.py           Shared data contracts
├── rag_decision.py         Retrieval decision and prompt logic
├── requirements.txt        Python dependencies
└── README.md
```

Generated dashboard runs are saved under `outputs/dashboard_runs/`. They are local runtime data and are not required in the GitHub repository.

## Requirements

- Windows, macOS, or Linux
- Python 3.12 recommended
- Internet access for installing Python dependencies
- Optional: [Ollama](https://ollama.com/) for the local Translation Copilot

## Setup

Open a terminal in the project folder. On Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On macOS or Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The project’s `.gitignore` excludes virtual environments, local `.env` settings, Python caches, and generated outputs. Do not commit credentials or environment folders.

## Start the dashboard

From the project root, run:

```bash
python -m dashboard.dashboard_server
```

Then open <http://127.0.0.1:8765> in your browser. The dashboard reads its prepared baseline, reference, retrieval, and member data from `handoffs/`. Comparison results and ratings are written to `outputs/dashboard_runs/`.

### Translation Copilot (optional)

The Copilot uses a local Ollama model and is separate from the regular comparison pipeline. Install Ollama, then download the default model:

```bash
ollama pull qwen2.5:7b
```

Start Ollama before using the Copilot. The dashboard can still be used for translation comparisons without the Copilot model. Optional settings such as the model name and local service URL can be placed in a local `.env` file; see `.env.example` for the available configuration keys.

## Run the pipeline

Run the project pipeline using the prepared handoff files:

```bash
python -m translation_pipeline.pipeline_runner
```

The pipeline writes generated results to `outputs/`. See command options with:

```bash
python -m translation_pipeline.pipeline_runner --help
```

## Run the demo

The demo uses sample inputs, lightweight stubs, and a mock language model:

```bash
python -m examples.pipeline_demo
```

It does not require API credentials or the dashboard’s Copilot model.

## Evaluation dependencies

`requirements.txt` includes SacreBLEU, COMET, and BERTScore. COMET and BERTScore may download model checkpoints the first time they are used, so their first run can take longer and require additional disk space. The dashboard’s informational GPU/TPU availability messages do not indicate a project error; CPU execution is supported.

## Configuration and credentials

To configure an optional hosted or OpenAI-compatible provider for translation generation, create a local environment file:

```powershell
Copy-Item .env.example .env
```

Add only the settings you need. Keep `.env` private and never upload API keys or other credentials to GitHub. The Translation Copilot uses Ollama locally by default; it does not silently switch to a hosted provider.

## Checks

Run the test suite with:

```bash
python -m pytest -q
```

## Sharing and GitHub

Include the source code, `dashboard/`, `translation_pipeline/`, `handoffs/`, `source/`, `stubs/`, `examples/`, `tests/`, and the setup files. Do not upload `.venv*` folders, `.env`, cache folders, or generated `outputs/`. Teammates can recreate the Python environment from `requirements.txt`.
