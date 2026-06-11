# Stonebranch UAC Task Viewer

A Python CLI tool that connects to the Stonebranch Universal Automation Center (UAC) 
Controller and displays detailed task information.

## Requirements

- Python 3.8+
- A UAC Personal Access Token (PAT)

## Setup

1. Clone the repository and navigate into it:
```bash
git clone <your-repo-url>
cd stonebraanch-eval
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Set your PAT as an environment variable — never hardcode it:
```bash
export UAC_TOKEN="your-token-here"
```

Optionally override the default controller URL:
```bash
export UAC_URL="https://your-controller.stonebranchdev.cloud"
```

## Usage

```bash
python3 main.py
```

## Example Output
Connecting to https://atlantatraining.stonebranchdev.cloud...
Connected successfully.
Fetching tasks...
==================================================

## Design Decisions

- **Environment variables for auth** — the PAT is never hardcoded so it's safe 
  to screen share and commit to Git
- **Two-phase fetch** — `list_tasks()` only returns summaries; a second call to 
  `get_task()` is needed for agent and command details
- **Agent field fallback** — some tasks store the agent in `agent`, others in 
  `agentVar`; the code checks both
- **Package exploration** — uac-api has sparse docs so I used Python's `inspect` 
  and `dir()` to read the source directly and understand available methods
- **Logging suppressed** — the package logs internal URLs by default; disabled 
  with `logging.disable()` for clean output

## Challenges

- The UAC Controller URL required no `/uc` prefix on version 8.0 despite the 
  docs showing it — discovered by testing both with curl
- The `description` field in the API response is actually called `summary` — 
  found by printing the raw response dict and inspecting field names directly