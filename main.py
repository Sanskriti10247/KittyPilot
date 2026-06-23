#!/usr/bin/env python3
"""
KittyPilot — Adorable AI-Powered Browser Control System
═══════════════════════════════════════════════════════

Entry point for the KittyPilot automation agent.
Initializes the browser context, starts the reasoning loop,
and launches the Hello Kitty themed terminal UI.

Usage:
    python main.py                  # Run with default shadcn form task
    python main.py --task "..."     # Run with a custom task description
    python main.py --headless       # Run browser in headless mode

Author: KittyPilot Developer
Version: 1.0.0
"""

import sys
import argparse
import signal

from kittypilot.config import load_config, validate_config, DEFAULT_TASK
from kittypilot.tools import BrowserTools
from kittypilot.agent import KittyPilotAgent
from kittypilot.ui import KittyPilotUI


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        Namespace with parsed arguments
    """
    parser = argparse.ArgumentParser(
        description="KittyPilot — Adorable AI-Powered Browser Control System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py                           # Run default Shadcn demo\n"
            "  python main.py --url google.com -t '...' # Navigate and automate\n"
            "  python main.py --interactive             # Run interactive prompt\n"
            "  python main.py --headless                # Run without browser window\n"
            "  python main.py --max-steps 15            # Limit steps to 15\n"
        ),
    )
    parser.add_argument(
        "--task", "-t",
        type=str,
        default=None,
        help="Custom automation task description",
    )
    parser.add_argument(
        "--url", "-u",
        type=str,
        default=None,
        help="Starting website URL to launch the browser on",
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Interactively prompt for starting URL and task",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser without displaying the window (headless mode)",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=None,
        help="Maximum agent reasoning steps",
    )
    parser.add_argument(
        "--provider", "-p",
        type=str,
        choices=["gemini", "huggingface"],
        default=None,
        help="LLM Provider (gemini or huggingface)",
    )
    parser.add_argument(
        "--model", "-m",
        type=str,
        default=None,
        help="Model ID override (Gemini model name or HF model ID)",
    )
    return parser.parse_args()


def main():
    """Orchestrates and executes the KittyPilot system."""
    # ── Initialize the UI first ──────
    ui = KittyPilotUI()

    # ── Display the Hello Kitty banner ────────────────────
    ui.show_banner()

    # ── Parse CLI arguments ───────────────────────────────
    args = parse_arguments()

    # ── Load configuration ────────────────────────────────
    try:
        config = load_config()
    except Exception as e:
        ui.log_error(f"Configuration load failed: {str(e)}")
        return 1

    # Apply overrides
    if args.headless:
        config.headless = True
    if args.max_steps:
        config.max_steps = args.max_steps
    if args.provider:
        config.llm_provider = args.provider.lower()
    if args.model:
        if config.llm_provider == "huggingface":
            config.hf_model_id = args.model
        else:
            config.gemini_model = args.model

    url = args.url
    task = args.task

    # Interactive mode: prompt the user for URL and task
    # Trigger interactively if requested via CLI, OR if no URL/task args are provided and we are in a terminal (TTY)
    interactive_by_default = not args.url and not args.task and sys.stdin.isatty()

    if args.interactive or interactive_by_default:
        ui.console.print("\n[bold #FF4081]🐱  Interactive Task Setup[/bold #FF4081]")
        choice = ui.console.input("  ❓  Run default Shadcn Form demo? (y/n) [y]: ").strip().lower()
        if choice in ('n', 'no'):
            url = ui.console.input("  🌐  Enter starting website URL (e.g. google.com): ").strip()
            task = ui.console.input("  📝  Enter task description: ").strip()

            while not url:
                url = ui.console.input("  ❌  URL cannot be empty. Enter starting website URL: ").strip()
            while not task:
                task = ui.console.input("  ❌  Task description cannot be empty. Enter task: ").strip()

    # Determine the final task — CLI args > interactive > default
    if url and task:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        config.task = f"Navigate to {url} , then perform this task: {task}"
    elif task:
        config.task = task
    elif url:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        config.task = f"Navigate to {url} and explore the page."
    # else: use DEFAULT_TASK from config (Shadcn form demo)

    # Validate configuration after applying overrides and prompts
    if not validate_config(config):
        return 1

    # ── Display configuration ─────────────────────────────
    ui.show_config(config)
    ui.show_task(config.task)

    # ── Initialize browser tools ──────────────────────────
    tools = BrowserTools(
        viewport_width=config.viewport_width,
        viewport_height=config.viewport_height,
        headless=config.headless,
    )

    # ── Initialize the AI agent ───────────────────────────
    agent = KittyPilotAgent(config=config, tools=tools, ui=ui)

    # ── Handle graceful shutdown ──────────────────────────
    def signal_handler(sig, frame):
        """Handle Ctrl+C gracefully."""
        ui.log_warning("\nFlight aborted by user — landing browser safely...")
        tools.close()
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    # ── Run the automation ────────────────────────────────
    try:
        success = agent.run(task=config.task)

        # Show the summary report
        ui.show_summary(agent.step_log, success=success)

        return 0 if success else 1

    except KeyboardInterrupt:
        ui.log_warning("\nFlight aborted by user")
        tools.close()
        return 1

    except Exception as e:
        ui.log_error(f"Flight system crash: {str(e)}")
        tools.close()
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
