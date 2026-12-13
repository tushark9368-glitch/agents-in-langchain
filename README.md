# LangChain ReAct Agents (VS Code / GitHub)

Clean, GitHub-ready version of the CampusX "Agents in LangChain" notebook.

The agent uses the **ReAct** pattern and has two tools:

| Tool | Purpose |
|------|---------|
| `duckduckgo_search` | Web search |
| `get_weather_data` | Current weather via [Weatherstack](https://weatherstack.com/) |

---

## Project structure

```
agents-in-langchain/
├── main.py            # Runnable agent script
├── requirements.txt
├── .env.example       # Template for secrets
├── .gitignore
└── README.md
```

---

## Setup (VS Code)

### 1. Clone / open the folder

```bash
# If you already have the folder open in VS Code, skip this
code agents-in-langchain
```

### 2. Create a virtual environment

**Windows (PowerShell)**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API keys

```bash
cp .env.example .env
```

Edit `.env` and put real values:

```env
OPENAI_API_KEY=sk-...
WEATHERSTACK_API_KEY=...
```

- OpenAI: https://platform.openai.com/api-keys  
- Weatherstack (free tier): https://weatherstack.com/

> **Never commit `.env`** — it is already in `.gitignore`.

### 5. Run the agent

```bash
python main.py
```

Example output flow:

1. Agent searches for the capital of Madhya Pradesh → **Bhopal**
2. Agent calls the weather tool for Bhopal
3. Prints the final combined answer

---

## Using your own query

Edit the `query` string near the bottom of `main.py`, or change the script to accept CLI arguments:

```python
import sys
query = sys.argv[1] if len(sys.argv) > 1 else "Your default question"
```

Then run:

```bash
python main.py "What is the capital of Rajasthan and its current weather?"
```

---

## VS Code tips

- Select the `.venv` interpreter: `Ctrl+Shift+P` → **Python: Select Interpreter**
- Recommended extensions: **Python**, **Pylance**, **Python Debugger**
- Optional: create `.vscode/settings.json` to auto-activate the venv (already ignored by git)

---

## Notes

- The original Colab notebook hard-coded API keys. This version loads them from environment variables only.
- `gpt-4o-mini` is used by default (cheap + capable). Change the model name in `main.py` if you prefer another model.
- DuckDuckGo search does not require an API key.
- Weatherstack free tier has rate limits; upgrade if you hit them.
