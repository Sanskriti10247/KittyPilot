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
  <strong>An adorable, AI-powered autonomous browser automation agent.</strong><br/>
  <sub>Smart. Adorable. Autonomous.</sub>
</p>

<p align="center">
  <code>KittyPilot</code> watches the screen, reasons about what to do next, and takes action — all on its own.<br/>
  Powered by <strong>Google Gemini</strong> vision-language models and <strong>Playwright</strong> browser automation.
</p>

---

## Overview

KittyPilot is an intelligent website automation agent that can navigate to a specific URL, interact with web elements, and perform form-filling operations **without manual intervention**. It serves as a mini-version of browser automation tools like [Browser Use](https://github.com/browser-use/browser-use), demonstrating AI-driven browser control and web automation.

### Target Task

The default demo navigates to **https://ui.shadcn.com/docs/forms/react-hook-form**, identifies the form elements on the page, and automatically fills in the **Username** and **Bio/Description** fields, then submits the form.

---

## Features

| | Feature | Description |
|---|---|---|
| 🧠 | **Visual Reasoning** | Uses Gemini's vision model to analyze screenshots and decide the next action |
| 🐾 | **Autonomous Execution** | Runs a full reasoning loop — no manual step-by-step intervention needed |
| 🎀 | **Themed Terminal UI** | Pastel pink dashboard with progress bars, spinners, and a flight summary report |
| 🌸 | **Multi-Provider** | Supports Google Gemini (vision) and Hugging Face inference models (text) |
| 💌 | **Modular Tools** | Click, type, scroll, navigate, screenshot — all as composable tool actions |
| 👻 | **Headless Mode** | Run without a visible browser window for background automation |
| 📸 | **Screenshot Logging** | Every step is captured and saved for debugging and review |

---

## Agent Architecture

KittyPilot follows a modular architecture with cleanly separated concerns:

```
┌──────────────────────────────────────────────────────────────┐
│                      main.py (Entry Point)                   │
│         CLI parsing, config loading, orchestration           │
└──────────────────────┬───────────────────────────────────────┘
                       │
         ┌─────────────┼──────────────┐
         │             │              │
         ▼             ▼              ▼
┌────────────┐  ┌────────────┐  ┌───────────┐
│  agent.py  │  │  tools.py  │  │  ui.py    │
│  Reasoning │  │  Browser   │  │  Terminal  │
│  Loop &    │◄─┤  Actions   │  │  Dashboard │
│  AI Prompt │  │ (Playwright│  │  (Rich)    │
└─────┬──────┘  └────────────┘  └───────────┘
      │
      ▼
┌────────────────┐
│  providers.py  │
│  Gemini / HF   │
│  API Wrappers  │
└────────────────┘
```

### How It Works — The Reasoning Loop

Each step of the agent loop:

1. **Capture** — Playwright takes a screenshot of the current page
2. **Extract** — JavaScript scrapes all visible interactive elements (buttons, inputs, links) with their coordinates
3. **Reason** — The screenshot + element list + task + history is sent to Gemini, which returns a JSON action
4. **Execute** — The action (`click_on_screen`, `send_keys`, `scroll`, `navigate_to_url`, etc.) is performed on the page
5. **Log** — The step is displayed in the terminal with reasoning, action, and result

The loop continues until the AI calls the `done` tool or the max step limit is reached.

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│  Screenshot │────▶│  Gemini AI   │────▶│  Tool Execution  │
│  + Elements │     │  (Reasoning) │     │  (Click/Type/…)  │
└─────────────┘     └──────────────┘     └─────────────────┘
       ▲                                          │
       └──────────────────────────────────────────┘
                    Loop until done
```

### Core Tools

The agent implements all seven required browser interaction tools:

| Tool | Description |
|---|---|
| `take_screenshot` | Capture the current state of the browser window |
| `open_browser` | Initialize and launch a Chromium browser instance |
| `navigate_to_url` | Direct the browser to a specific URL |
| `click_on_screen(x, y)` | Perform mouse clicks at specified coordinates |
| `send_keys` | Input text into form fields or text areas |
| `scroll` | Scroll the page to reveal hidden elements |
| `double_click` | Perform double-click actions when necessary |

---

## Quick Start

### Prerequisites

- Python **3.10+**
- A **Google Gemini API key** ([get one here](https://aistudio.google.com/app/api-keys)) — recommended for visual reasoning
- Or a **Hugging Face token** — text-only mode (no screenshot analysis)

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
# For Gemini (recommended — supports visual reasoning)
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_key_here

# — OR — for Hugging Face (text-only, no screenshot analysis)
LLM_PROVIDER=huggingface
HF_TOKEN=your_token_here
```

### Run the Default Demo

```bash
python main.py
```

This will launch Chromium, navigate to the Shadcn form page, fill in the Username and Description fields, and submit.

---

## Usage

```bash
# Run the default Shadcn form-filling demo
python main.py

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
| `--max-steps` | | Maximum reasoning steps before stopping (default: 25) |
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
│   ├── agent.py             # Core reasoning loop + AI system prompt
│   ├── tools.py             # Playwright browser actions (click, type, scroll…)
│   ├── providers.py         # LLM API wrappers (Gemini, Hugging Face)
│   └── ui.py                # Rich terminal UI — themed panels, progress, reports
│
└── runs/                    # Auto-generated per-run screenshot logs
    └── run_YYYYMMDD_HHMMSS/
        ├── screenshots/     # Step-by-step screenshots
        ├── pages/           # HTML source + element dumps per step
        ├── run_log.json     # Structured action log
        └── summary.md       # Flight summary report
```

---

## Error Handling

KittyPilot includes robust error handling:

- **Network timeouts** — 30-second timeout on navigation with graceful fallback
- **Element not found** — The AI re-reasons with updated context if an action fails
- **Consecutive failures** — Aborts after 3 consecutive AI reasoning failures
- **Graceful shutdown** — `Ctrl+C` safely closes the browser before exiting
- **Configuration validation** — Checks for missing/placeholder API keys before starting

---

## Terminal UI

KittyPilot's terminal interface is built with [Rich](https://github.com/Textualize/rich) and features:

- **Gradient ASCII banner** with a cat mascot
- **Configuration panel** with masked API keys
- **Step panels** with inline progress bars (`[██████░░░░] 3/10`)
- **Clean dividers** with styled section titles
- **Flight Report** — a summary table of all actions, pass/fail counts, and total time

---

## Dependencies

| Package | Purpose |
|---|---|
| `playwright` | Browser automation (Chromium control) |
| `google-genai` | Google Gemini API client (vision + text) |
| `huggingface-hub` | Hugging Face Inference API client |
| `python-dotenv` | Environment variable management |
| `rich` | Terminal UI, panels, tables, spinners |
| `Pillow` | Screenshot optimization and resizing |

---

## License

This project is for educational and personal use.

---

<p align="center">
  <sub>Built with 💕 and a lot of pastel pink.</sub>
</p>
