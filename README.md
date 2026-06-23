<p align="center">
  <img src="https://img.shields.io/badge/KittyPilot-v1.0.0-FF85A2?style=for-the-badge&labelColor=1a1a2e" alt="Version"/>
  <img src="https://img.shields.io/badge/Python-3.10+-FF85A2?style=for-the-badge&logo=python&logoColor=white&labelColor=1a1a2e" alt="Python"/>
  <img src="https://img.shields.io/badge/Playwright-Latest-FFAEC9?style=for-the-badge&logo=playwright&logoColor=white&labelColor=1a1a2e" alt="Playwright"/>
  <img src="https://img.shields.io/badge/Gemini_AI-2.0_Flash-FF4081?style=for-the-badge&logo=google&logoColor=white&labelColor=1a1a2e" alt="Gemini"/>
</p>

<h1 align="center">
  🎀 KittyPilot
</h1>

<p align="center">
  <strong>An adorable, AI-powered autonomous browser pilot.</strong><br/>
  <sub>Smart. Adorable. Autonomous.</sub>
</p>

<p align="center">
  <code>KittyPilot</code> watches your screen, thinks about what to do next, and takes action — all on its own.<br/>
  Powered by <strong>Google Gemini</strong> vision-language models and <strong>Playwright</strong> browser automation.
</p>

---

## What is KittyPilot?

KittyPilot is an **autonomous browser agent** that can complete web tasks by itself. Give it a goal — like *"fill out this form"* or *"search for flights to Tokyo"* — and it will:

1. **See** the page (takes a screenshot)
2. **Think** about what to do next (sends it to Gemini AI for visual reasoning)
3. **Act** on the page (click, type, scroll, navigate)
4. **Repeat** until the task is done

All wrapped in a beautiful Hello Kitty-inspired terminal UI with progress tracking, flight reports, and pastel pink everything.

---

## Features

| | Feature | Description |
|---|---|---|
| 🧠 | **Visual Reasoning** | Uses Gemini's vision model to analyze screenshots and decide the next action |
| 🐾 | **Autonomous Execution** | Runs a full reasoning loop — no manual step-by-step intervention needed |
| 🎀 | **Themed Terminal UI** | Pastel pink dashboard with progress bars, spinners, and a flight summary report |
| 🌸 | **Multi-Provider** | Supports Google Gemini and Hugging Face inference models |
| 💌 | **Modular Tools** | Click, type, scroll, navigate, screenshot — all as composable tool actions |
| 👻 | **Headless Mode** | Run without a visible browser window for background automation |
| 📸 | **Screenshot Logging** | Every step is captured and saved for debugging and review |

---

## Quick Start

### Prerequisites

- Python **3.10+**
- A **Google Gemini API key** ([get one here](https://aistudio.google.com/app/api-keys)) or a **Hugging Face token**

### Install

```bash
# Clone the repo
git clone https://github.com/Sanskriti10247/KittyPilot.git
cd KittyPilot

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install browser engine
playwright install chromium
```

### Configure

```bash
cp .env.example .env
```

Open `.env` and add your API key:

```env
# For Gemini (default)
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_key_here

# — OR — for Hugging Face
LLM_PROVIDER=huggingface
HF_TOKEN=your_token_here
```

### Run

```bash
python main.py
```

That's it. KittyPilot will launch, open a browser, and start completing the default task.

---

## Usage

```bash
# Run with a custom task
python main.py --task "Search for cute kittens on Google"

# Open a specific URL first, then run a task
python main.py --url wikipedia.org --task "Find the history of Hello Kitty"

# Interactive mode — prompts you for URL and task
python main.py --interactive

# Run in headless mode (no visible browser)
python main.py --headless

# Limit the number of reasoning steps
python main.py --max-steps 10

# Use a specific provider and model
python main.py --provider gemini --model gemini-2.0-flash
```

### CLI Reference

| Flag | Short | Description |
|---|---|---|
| `--task` | `-t` | Custom task description for the agent |
| `--url` | `-u` | Starting URL to navigate to before the task |
| `--interactive` | `-i` | Prompt for URL and task interactively |
| `--headless` | | Run browser without a visible window |
| `--max-steps` | | Maximum reasoning steps before stopping |
| `--provider` | `-p` | LLM provider: `gemini` or `huggingface` |
| `--model` | `-m` | Model ID override |

---

## Project Structure

```
KittyPilot/
├── main.py                  # Entry point — CLI parsing, orchestration
├── requirements.txt         # Python dependencies
├── .env.example             # Configuration template
│
├── kittypilot/
│   ├── __init__.py          # Package metadata
│   ├── config.py            # Environment loading, defaults, validation
│   ├── agent.py             # Core reasoning loop + Gemini system prompt
│   ├── tools.py             # Playwright browser actions (click, type, scroll…)
│   ├── providers.py         # LLM API wrappers (Gemini, Hugging Face)
│   └── ui.py                # Rich terminal UI — themed panels, progress, reports
│
└── runs/                    # Auto-generated per-run screenshot logs
    └── run_YYYYMMDD_HHMMSS/
        └── screenshots/
```

---

## How It Works

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│  Screenshot │────▶│  Gemini AI   │────▶│  Tool Execution  │
│  (Playwright)│     │  (Reasoning) │     │  (Click/Type/…)  │
└─────────────┘     └──────────────┘     └─────────────────┘
       ▲                                          │
       └──────────────────────────────────────────┘
                    Loop until done
```

Each iteration:
1. **Capture** — Playwright takes a screenshot of the current page
2. **Reason** — The screenshot + task + history is sent to Gemini, which returns a JSON action
3. **Execute** — The action (click, type, scroll, navigate, etc.) is performed on the page
4. **Log** — The step is displayed in the terminal with reasoning, action, and result

The loop continues until the AI calls the `done` tool or the max step limit is reached.

---

## Terminal UI

KittyPilot's terminal interface is built with [Rich](https://github.com/Textualize/rich) and features:

- **Gradient ASCII banner** with a cat mascot
- **Configuration panel** with masked API keys
- **Step panels** with inline progress bars (`[██████░░░░] 3/10`)
- **Clean `─` dividers** with styled section titles
- **Flight Report** — a summary table of all actions, pass/fail counts, and total time
- **Smooth `dots12` spinner** while the AI is thinking

---

## License

This project is for educational and personal use.

---

<p align="center">
  <sub>Built with 💕 and a lot of pastel pink.</sub>
</p>
