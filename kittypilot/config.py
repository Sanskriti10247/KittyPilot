"""
KittyPilot Configuration Module
═══════════════════════════════

Handles loading and validation of environment variables and
application settings. Uses python-dotenv for .env file support.
"""

import os
import sys
from pathlib import Path
from dataclasses import dataclass, field
from datetime import datetime
from dotenv import load_dotenv


# ═══════════════════════════════════════════════════════════
#  Default Configuration Values
# ═══════════════════════════════════════════════════════════

DEFAULT_MODEL = "gemini-2.0-flash"
DEFAULT_HF_MODEL = "google/gemma-3-27b-it"
DEFAULT_VIEWPORT_WIDTH = 1280
DEFAULT_VIEWPORT_HEIGHT = 720
DEFAULT_MAX_STEPS = 25
DEFAULT_HEADLESS = False

# Default task for the agent
DEFAULT_TASK = (
    "Navigate to https://ui.shadcn.com/docs/forms/react-hook-form , "
    "scroll down to find the form on the page, "
    "click on the Username input field and type 'Sanskriti10247', "
    "then look for a Bio or Description textarea field and fill it with "
    "'Hello! This form was filled autonomously by KittyPilot, an AI-powered browser automation agent.', "
    "then click the Submit button to submit the form."
)

# Runs parent directory
RUNS_DIR = Path("runs")


@dataclass
class AgentConfig:
    """Configuration container for the KittyPilot system.

    Attributes:
        llm_provider:   The LLM provider ("gemini" or "huggingface")
        gemini_api_key: Google Gemini API key (optional if using huggingface)
        gemini_model:   Gemini model identifier
        hf_token:       Hugging Face API token (optional if using gemini)
        hf_model_id:    Hugging Face model ID
        headless:       Whether to run the browser without a visible window
        viewport_width: Browser viewport width in pixels
        viewport_height: Browser viewport height in pixels
        max_steps:      Maximum number of agent reasoning steps
        task:           The automation task description
        run_dir:        Directory for this specific run's outputs
        screenshot_dir: Directory for saving screenshots inside run_dir
        pages_dir:      Directory for saving page source/elements inside run_dir
    """

    llm_provider: str = "gemini"
    gemini_api_key: str = ""
    gemini_model: str = DEFAULT_MODEL
    hf_token: str = ""
    hf_model_id: str = DEFAULT_HF_MODEL
    headless: bool = DEFAULT_HEADLESS
    viewport_width: int = DEFAULT_VIEWPORT_WIDTH
    viewport_height: int = DEFAULT_VIEWPORT_HEIGHT
    max_steps: int = DEFAULT_MAX_STEPS
    task: str = DEFAULT_TASK
    run_dir: Path = None
    screenshot_dir: Path = None
    pages_dir: Path = None


def load_config() -> AgentConfig:
    """Load configuration from environment variables and .env file.

    Searches for a .env file in the project root directory and loads
    any defined variables. Environment variables take precedence over
    .env file values. Creates a dedicated run directory for the current
    execution.

    Returns:
        AgentConfig: Validated configuration object
    """
    # Load .env file from project root
    project_root = Path(__file__).parent.parent
    env_path = project_root / ".env"
    load_dotenv(env_path)

    # ── Parse LLM provider and API keys ─────────────────────
    provider = os.getenv("LLM_PROVIDER", "gemini").strip().lower()
    if provider not in ("gemini", "huggingface"):
        print(f"\n❌ Unknown LLM_PROVIDER '{provider}'. Defaulting to 'gemini'.")
        provider = "gemini"

    gemini_api_key = os.getenv("GEMINI_API_KEY", "").strip()
    hf_token = os.getenv("HF_TOKEN", "").strip()
    hf_model_id = os.getenv("HF_MODEL_ID", DEFAULT_HF_MODEL).strip()
    gemini_model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip()

    # Validation will be done by validate_config after CLI overrides are applied

    # ── Parse optional settings ─────────────────────────────
    headless = os.getenv("HEADLESS", str(DEFAULT_HEADLESS)).lower() in (
        "true", "1", "yes"
    )

    viewport_w = int(os.getenv("VIEWPORT_WIDTH", str(DEFAULT_VIEWPORT_WIDTH)))
    viewport_h = int(os.getenv("VIEWPORT_HEIGHT", str(DEFAULT_VIEWPORT_HEIGHT)))
    max_steps = int(os.getenv("MAX_STEPS", str(DEFAULT_MAX_STEPS)))

    # ── Create Unique Run Directory ─────────────────────────
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = project_root / RUNS_DIR / f"run_{timestamp}_running"
    run_dir.mkdir(parents=True, exist_ok=True)

    screenshot_dir = run_dir / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    pages_dir = run_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    return AgentConfig(
        llm_provider=provider,
        gemini_api_key=gemini_api_key,
        gemini_model=gemini_model,
        hf_token=hf_token,
        hf_model_id=hf_model_id,
        headless=headless,
        viewport_width=viewport_w,
        viewport_height=viewport_h,
        max_steps=max_steps,
        run_dir=run_dir,
        screenshot_dir=screenshot_dir,
        pages_dir=pages_dir,
    )


def validate_config(config: AgentConfig) -> bool:
    """Validate that the required keys are present for the configured LLM provider.

    Args:
        config: Loaded AgentConfig instance

    Returns:
        bool: True if configuration is valid, False otherwise
    """
    if config.llm_provider == "gemini":
        if not config.gemini_api_key or "your_" in config.gemini_api_key:
            print("\n❌ GEMINI_API_KEY is not set or is still a placeholder!")
            print("   1. Edit your .env file")
            print("   2. Replace 'your_gemini_api_key_here' with your actual Google Gemini API key")
            print("   3. Get a key at: https://aistudio.google.com/app/api-keys\n")
            return False
    elif config.llm_provider == "huggingface":
        if not config.hf_token or "your_" in config.hf_token:
            print("\n❌ HF_TOKEN is not set or is still a placeholder!")
            print("   1. Edit your .env file")
            print("   2. Replace 'your_hf_token_here' with your actual Hugging Face Access Token")
            print("   3. Get a token at: https://huggingface.co/settings/tokens\n")
            return False
    return True



