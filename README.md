# Hate speech detection (CrewAI + Streamlit)

Small [CrewAI](https://github.com/joaomdmoura/crewAI) project with a Streamlit interface for running a single hate speech detection agent. It classifies input text as **hate speech** or **no hate speech**, using an LLM routed through [OpenRouter](https://openrouter.ai/).

## Layout


| File        | Purpose                                                                                                              |
| ----------- | -------------------------------------------------------------------------------------------------------------------- |
| `agents.py` | Loads environment variables, configures the OpenRouter-backed `LLM`, and defines the **Hate Speech Detector** agent. |
| `tasks.py`  | Defines `create_task(user_input)` with detection instructions and expected output format.                            |
| `main.py`   | Exposes `run_agent(user_input)` that builds the `Crew`, executes `crew.kickoff()`, and returns the result.           |
| `app.py`    | Streamlit app that takes user text input, calls `run_agent`, and displays the response.                              |


## Prerequisites

- Python 3.10+ (recommended; use whatever your CrewAI version supports)
- An [OpenRouter](https://openrouter.ai/) API key

## Setup

### Virtual environment

Create a virtual environment (optional but recommended).

### Dependencies

This repo does not ship a lockfile; install at least:

```bash
pip install crewai python-dotenv streamlit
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

### Streamlit app (recommended)

From the repository root:

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in your terminal, enter text, and click **Analyze**.

### Python function usage (optional)

`main.py` exposes `run_agent(user_input)` for programmatic use:

```bash
python -c "from main import run_agent; print(run_agent('I hate everyone from that country'))"
```

## Expected behavior

The task's `expected_output` asks the model to respond with:

- `**hate speech**` or `**no hate speech**`
- A brief explanation for the decision

