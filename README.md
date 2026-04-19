# Phase-1: Hate speech detection (CrewAI)

Small [CrewAI](https://github.com/joaomdmoura/crewAI) example that runs a single agent on a single task: classify input text as **hate speech** or **no hate speech**, using an LLM routed through [OpenRouter](https://openrouter.ai/).

## Layout

| File | Purpose |
|------|---------|
| `agents.py` | Loads environment variables, configures the OpenRouter-backed `LLM`, and defines the **Hate Speech Detector** agent. |
| `tasks.py` | Defines `hate_speech_detection_task`: step-by-step instructions and `{text}` placeholder for the input. |
| `main.py` | Builds a `Crew` with that agent and task, passes a sample string, runs `crew.kickoff`, and prints the result. |

## Prerequisites

- Python 3.10+ (recommended; use whatever your CrewAI version supports)
- An [OpenRouter](https://openrouter.ai/) API key

## Setup

### Virtual environment

Create a virtual environment (optional but recommended).

### Dependencies

This repo does not ship a lockfile; install at least:

```bash
pip install crewai python-dotenv
```

### Environment variables

In the project root (or wherever you run the app from), create a `.env` file with:

```env
OPENROUTER_API_KEY=your_key_here
```

Do not commit `.env` or expose your API key in repositories or screenshots.

## Configuration

The LLM is defined in `agents.py` with:

- **Model**: `openrouter/openai/gpt-oss-120b:free` (change this string to use another OpenRouter model)
- **Base URL**: `https://openrouter.ai/api/v1`

Adjust the model id or base URL there if you switch providers or models.

## Run

From the repository root:

```bash
cd agents/Phase-1
python main.py
```

If your shell is already in `agents/Phase-1`, run:

```bash
python main.py
```

`main.py` currently analyzes a hard-coded sample sentence. To try your own text, change the `text` variable in `main.py` or extend the script to read from stdin or a file.

## Expected behavior

The task's `expected_output` asks the model to answer with **`hate speech`** or **`no hate speech`**. The printed `Response:` line is CrewAI's consolidated output from that run.
