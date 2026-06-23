# 🎀 KittyPilot — Adorable AI-Powered Browser Assistant 🎀

<div align="center">

```
   /\___/\   🎀 KittyPilot 🎀
  (  o o  )  AI-Powered Browser Control
  (  =^=  )  "Smart, Adorable, Autonomous."
  (_______)  🐾 🐾 🐾 🐾 🐾 🐾 🐾 🐾 🐾 🐾
```

**An intelligent, hello kitty-themed browser automation assistant powered by Gemini AI and Playwright**

[![Python](https://img.shields.io/badge/Python-3.10+-ff69b4?logo=python)](https://python.org)
[![Playwright](https://img.shields.io/badge/Playwright-Latest-ffb6c1?logo=playwright)](https://playwright.dev)
[![Gemini](https://img.shields.io/badge/Gemini_AI-2.0_Flash-hotpink)](https://ai.google.dev)

</div>

---

## 🌸 Overview

KittyPilot is an autonomous web browser interaction assistant inspired by modern agentic frameworks. Designed with a subtle Hello Kitty aesthetic, it utilizes **Google Gemini's vision-language model** or **Hugging Face instruction models** to view pages, analyze user layouts, and execute browser steps to complete tasks.

### Features
- 🐾 **Visual Page Analysis**: Scrapes interactive coordinates and analyzes screenshots to determine action positions.
- 🎀 **Pastel Terminal UI**: A gorgeous Hello Kitty themed console dashboard with custom spinners, colored logs, and flight report metrics.
- 🌸 **Anti-Detection Measures**: Employs human-like delays, screen coordinates, and browser control flags.
- 💌 **Modular Tool Actions**: Leverages modular commands like screenshot, click, scroll, double-click, and send keys.

---

## 🏗️ Project Architecture

```
KittyPilot/
├── main.py                 # Core entry point (CLI & setup prompt)
├── requirements.txt        # Package dependencies
├── .env.example           # Config template
├── .env                   # Configuration credentials
├── kittypilot/
│   ├── __init__.py        # Package initialization
│   ├── config.py          # Settings and default tasks
│   ├── tools.py           # Playwright browser interactions
│   ├── agent.py           # AI agent reasoning loop & prompt instructions
│   ├── providers.py       # API connection wrappers (Gemini, Hugging Face)
│   └── ui.py              # Hello Kitty themed Rich console UI
└── screenshots/           # Captured flight screenshots
```

---

## 🚀 Setup & Launch

### Prerequisites
- Python 3.10 or higher
- A Google Gemini API Key (get one at [Google AI Studio](https://aistudio.google.com/app/api-keys)) or a Hugging Face Token.

### Installation Steps

1. **Activate Virtual Environment** (Optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Browser Dependencies**:
   ```bash
   playwright install chromium
   ```

4. **Add Configuration**:
   ```bash
   cp .env.example .env
   # Add your GEMINI_API_KEY or HF_TOKEN to the file.
   ```

---

## 🐾 Execution Options

```bash
# Run the default Shadcn Form filling flight
python main.py

# Launch a custom flight task
python main.py --task "Search for cute kitten pictures on Google"

# Navigate to a URL and run a task
python main.py --url wikipedia.org --task "Find the history of Hello Kitty"

# Run browser in headless mode (hidden window)
python main.py --headless

# Set custom reasoning step limit
python main.py --max-steps 12
```

---

## 💖 Custom Theme

KittyPilot features a subtle Hello Kitty terminal UI theme powered by the `Rich` library:
- **Soft Pastel Colors**: Pink, Rose, Mint Green, Lilac, Warm Yellow.
- **Cute Playwright Icons**: Bows (🎀), Paws (🐾), Flowers (🌸), Hearts (💕, 💝, 💖), Letters (💌).
- **Pulsing hearts thinking spinner**: Custom status loader while the pilot is planning the next move.
- **Flight Journey Report**: A final report summarizing completed actions, failed actions, and duration.
