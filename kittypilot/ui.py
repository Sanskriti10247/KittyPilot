"""
KittyPilot Terminal UI Module
═════════════════════════════

Provides a beautiful, pastel Hello Kitty themed terminal dashboard using the Rich library.
Logs execution steps with cute icons, custom spinners, and color-coded status panels.
"""

import time
from contextlib import contextmanager
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.columns import Columns
from rich.align import Align
from rich.rule import Rule
from rich.live import Live
from rich.spinner import Spinner
from rich.style import Style
from rich.progress import BarColumn, Progress, TextColumn, SpinnerColumn
from rich.padding import Padding
from rich import box


# ═══════════════════════════════════════════════════════════
#  Hello Kitty Pastel Theme Palette
#  Tuned for visibility on both dark & light terminals
# ═══════════════════════════════════════════════════════════

COLORS = {
    "primary":    "#FF85A2",   # Sweet Pastel Pink — main brand
    "secondary":  "#FFAEC9",   # Soft Rose Pink — accents
    "accent":     "#FF4081",   # Hot Pink — titles and emphasis
    "success":    "#7DCEA0",   # Mint Green — success states
    "warning":    "#F7DC6F",   # Soft Gold — warnings
    "error":      "#FF3366",   # Bow Red — errors
    "info":       "#D7BDE2",   # Soft Lavender — informational
    "muted":      "#BB8FA9",   # Dusty Rose — secondary text
    "reasoning":  "#E8AEB7",   # Warm Pink — AI reasoning
    "dim":        "#9B7A8E",   # Muted Mauve — borders, subtle text
    "text":       "#F8E8EE",   # Warm White — readable body text
}

# Themed cute icons for Playwright actions
TOOL_ICONS = {
    "take_screenshot": "📸",
    "open_browser":    "🐾",
    "navigate_to_url": "🌸",
    "click_on_screen": "💕",
    "send_keys":       "💌",
    "scroll":          "🐱",
    "double_click":    "💝",
    "done":            "✨",
}

# Status icons
STATUS_OK = "✓"
STATUS_FAIL = "✗"


class KittyPilotUI:
    """Rich-powered terminal interface for the KittyPilot browser assistant.

    Provides beautiful custom banners, styled panels, and summary reports.
    """

    def __init__(self):
        """Initialize the terminal UI with a Rich console."""
        self.console = Console()
        self.start_time = time.time()
        self._max_steps = 25  # updated by show_config

    # ───────────────────────────────────────────────────────
    #  Banner — Displayed once at startup
    # ───────────────────────────────────────────────────────

    def show_banner(self):
        """Display the KittyPilot ASCII art banner with pink pastel gradient styling."""

        # Compact, clean cat + title block
        cat_art = [
            r"      /\_/\  ",
            r"     ( o.o ) ",
            r"      > ^ <  ",
        ]

        title_art = [
            "██╗  ██╗██╗████████╗████████╗██╗   ██╗",
            "██║ ██╔╝██║╚══██╔══╝╚══██╔══╝╚██╗ ██╔╝",
            "█████╔╝ ██║   ██║      ██║    ╚████╔╝ ",
            "██╔═██╗ ██║   ██║      ██║     ╚██╔╝  ",
            "██║  ██╗██║   ██║      ██║      ██║   ",
            "╚═╝  ╚═╝╚═╝   ╚═╝      ╚═╝      ╚═╝   ",
        ]

        pilot_art = [
            "██████╗ ██╗██╗      ██████╗ ████████╗",
            "██╔══██╗██║██║     ██╔═══██╗╚══██╔══╝",
            "██████╔╝██║██║     ██║   ██║   ██║   ",
            "██╔═══╝ ██║██║     ██║   ██║   ██║   ",
            "██║     ██║███████╗╚██████╔╝   ██║   ",
            "╚═╝     ╚═╝╚══════╝ ╚═════╝    ╚═╝   ",
        ]

        # Gradient from hot pink → soft pink → rose → back
        title_gradient = [
            "#FF2E63", "#FF4081", "#FF527F",
            "#FF6B8B", "#FF85A2", "#FFAEC9",
        ]

        self.console.print()

        # Cat face — centered above
        for line in cat_art:
            self.console.print(
                Align.center(Text(line, style=Style(color="#FF85A2", bold=True)))
            )

        self.console.print()

        # KITTY block
        for i, line in enumerate(title_art):
            color = title_gradient[i % len(title_gradient)]
            self.console.print(
                Align.center(Text(line, style=Style(color=color, bold=True)))
            )

        # PILOT block — reversed gradient
        reversed_gradient = list(reversed(title_gradient))
        for i, line in enumerate(pilot_art):
            color = reversed_gradient[i % len(reversed_gradient)]
            self.console.print(
                Align.center(Text(line, style=Style(color=color, bold=True)))
            )

        self.console.print()

        # Tagline
        tagline = Text()
        tagline.append("  🎀  ", style="bold")
        tagline.append("Smart. Adorable. Autonomous.", style=Style(color="#FF85A2", bold=True, italic=True))
        tagline.append("  🎀  ", style="bold")
        self.console.print(Align.center(tagline))

        # Subtitle
        subtitle = Text()
        subtitle.append("AI-Powered Browser Pilot", style=Style(color=COLORS["muted"], italic=True))
        subtitle.append("  ·  ", style=Style(color=COLORS["dim"]))
        subtitle.append("v1.0.0", style=Style(color=COLORS["dim"]))
        self.console.print(Align.center(subtitle))

        self.console.print()
        self.console.print(Rule(style=COLORS["dim"], characters="─"))
        self.console.print()

    # ───────────────────────────────────────────────────────
    #  Configuration Panel
    # ───────────────────────────────────────────────────────

    def show_config(self, config):
        """Display the current configuration in a styled pastel pink panel.

        Args:
            config: AgentConfig object with current settings
        """
        self._max_steps = config.max_steps

        table = Table(
            show_header=False,
            box=None,
            padding=(0, 2),
            expand=True,
        )
        table.add_column("Key", style=f"bold {COLORS['info']}", width=20)
        table.add_column("Value", style=f"bold {COLORS['text']}")

        table.add_row("🐱  Provider", config.llm_provider.upper())

        if config.llm_provider == "huggingface":
            hf_token = config.hf_token
            masked = hf_token[:8] + "•" * 16 + hf_token[-4:] if len(hf_token) > 12 else "••••••••"
            table.add_row("🔑  Token", masked)
            table.add_row("🧠  Model", config.hf_model_id)
        else:
            gk = config.gemini_api_key
            masked = gk[:8] + "•" * 16 + gk[-4:] if len(gk) > 12 else "••••••••"
            table.add_row("🔑  API Key", masked)
            table.add_row("🧠  Model", config.gemini_model)

        table.add_row("🖥️   Viewport", f"{config.viewport_width}×{config.viewport_height}")
        table.add_row("👻  Headless", "Yes" if config.headless else "No")
        table.add_row("🔄  Max Steps", str(config.max_steps))

        panel = Panel(
            table,
            title=f"[bold {COLORS['accent']}]🎀  Configuration[/bold {COLORS['accent']}]",
            subtitle=f"[{COLORS['dim']}]run: {config.run_dir.name}[/{COLORS['dim']}]",
            border_style=COLORS["dim"],
            box=box.ROUNDED,
            padding=(1, 2),
        )
        self.console.print(panel)

    # ───────────────────────────────────────────────────────
    #  Task Display
    # ───────────────────────────────────────────────────────

    def show_task(self, task: str):
        """Display the automation task in a highlighted pink panel.

        Args:
            task: The task description string
        """
        content = Text()
        content.append("  ", style="")
        content.append(task, style=Style(color=COLORS["text"], italic=True))

        panel = Panel(
            content,
            title=f"[bold {COLORS['accent']}]🎯  Mission Objective[/bold {COLORS['accent']}]",
            border_style=COLORS["accent"],
            box=box.HEAVY,
            padding=(1, 2),
        )
        self.console.print(panel)
        self.console.print()

    # ───────────────────────────────────────────────────────
    #  Step Logging
    # ───────────────────────────────────────────────────────

    def log_step(self, step_num: int, tool: str, args: dict, reasoning: str):
        """Display a richly formatted agent step with cute icons.

        Args:
            step_num:  Current step number
            tool:      Tool name being executed
            args:      Tool arguments dictionary
            reasoning: AI's reasoning for this action
        """
        icon = TOOL_ICONS.get(tool, "🐾")

        # Build step header with progress indicator
        progress_text = Text()
        filled = step_num
        total = self._max_steps
        bar_len = 20
        filled_len = int(bar_len * filled / total) if total > 0 else 0
        bar = "█" * filled_len + "░" * (bar_len - filled_len)
        progress_text.append(f"  [{bar}] ", style=Style(color=COLORS["primary"]))
        progress_text.append(f"{step_num}/{total}", style=Style(color=COLORS["muted"], bold=True))

        # Content sections
        content = Text()

        # Reasoning block
        content.append("  💭  ", style="bold")
        content.append("Reasoning\n", style=Style(color=COLORS["info"], bold=True))
        content.append(f"       {reasoning}\n\n", style=Style(color=COLORS["reasoning"]))

        # Tool + args on one visual line
        content.append("  🔧  ", style="bold")
        content.append("Action  ", style=Style(color=COLORS["info"], bold=True))
        content.append(f"{tool}", style=Style(color=COLORS["primary"], bold=True))

        if args:
            args_str = ", ".join(f"{k}={repr(v)}" for k, v in args.items())
            content.append(f"  ({args_str})", style=Style(color=COLORS["muted"]))

        content.append("\n", style="")

        # Compose the panel
        group = Group(progress_text, Text(""), content)

        panel = Panel(
            group,
            title=f"[bold {COLORS['accent']}]{icon}  Step {step_num}[/bold {COLORS['accent']}]",
            border_style=COLORS["primary"],
            box=box.ROUNDED,
            padding=(0, 1),
        )
        self.console.print(panel)

    # ───────────────────────────────────────────────────────
    #  Result Logging
    # ───────────────────────────────────────────────────────

    def log_result(self, success: bool, message: str):
        """Display the result of a tool execution.

        Args:
            success: Whether the tool executed successfully
            message: Result description
        """
        if success:
            color = COLORS["success"]
            icon = "  ✓ "
            label = "OK"
        else:
            color = COLORS["error"]
            icon = "  ✗ "
            label = "FAIL"

        result_text = Text()
        result_text.append(icon, style=Style(color=color, bold=True))
        result_text.append(f" [{label}] ", style=Style(color=color, bold=True))
        result_text.append(message, style=Style(color=COLORS["muted"]))

        self.console.print(result_text)
        self.console.print()

    # ───────────────────────────────────────────────────────
    #  AI Thinking Spinner
    # ───────────────────────────────────────────────────────

    @contextmanager
    def thinking(self, message: str = "KittyPilot is thinking..."):
        """Context manager showing a smooth spinner during processing.

        Args:
            message: Text to display alongside the spinner
        """
        spinner_text = Text()
        spinner_text.append("  🐱  ", style="bold")
        spinner_text.append(message, style=Style(color=COLORS["reasoning"], italic=True))

        with self.console.status(
            spinner_text,
            spinner="dots12",
            spinner_style=COLORS["primary"],
        ):
            yield

    # ───────────────────────────────────────────────────────
    #  Info / Warning / Error Messages
    # ───────────────────────────────────────────────────────

    def log_info(self, message: str):
        """Display an informational message."""
        text = Text()
        text.append("  🌸  ", style="bold")
        text.append(message, style=Style(color=COLORS["muted"]))
        self.console.print(text)

    def log_warning(self, message: str):
        """Display a warning message."""
        text = Text()
        text.append("  ⚠️   ", style="bold")
        text.append(message, style=Style(color=COLORS["warning"], bold=True))
        self.console.print(text)

    def log_error(self, message: str):
        """Display an error message in a compact pink/red panel."""
        panel = Panel(
            Text(message, style=Style(color=COLORS["error"], bold=True)),
            title=f"[bold {COLORS['error']}]✗  Error[/bold {COLORS['error']}]",
            border_style=COLORS["error"],
            box=box.ROUNDED,
            padding=(0, 2),
        )
        self.console.print(panel)

    def log_screenshot(self, path: str):
        """Display a screenshot save notification."""
        text = Text()
        text.append("  📸  ", style="bold")
        text.append("Screenshot → ", style=Style(color=COLORS["dim"]))
        text.append(path, style=Style(color=COLORS["muted"], underline=True))
        self.console.print(text)

    # ───────────────────────────────────────────────────────
    #  Section Dividers
    # ───────────────────────────────────────────────────────

    def divider(self, title: str = ""):
        """Print a clean styled horizontal divider."""
        self.console.print()
        if title:
            self.console.print(
                Rule(
                    title=f"[bold {COLORS['accent']}] {title} [/bold {COLORS['accent']}]",
                    style=COLORS["dim"],
                    characters="─",
                )
            )
        else:
            self.console.print(Rule(style=COLORS["dim"], characters="─"))
        self.console.print()

    # ───────────────────────────────────────────────────────
    #  Summary Report
    # ───────────────────────────────────────────────────────

    def show_summary(self, steps: list, success: bool = True):
        """Display a summary table of all actions taken by the pilot.

        Args:
            steps:   List of step dictionaries
            success: Whether the overall task completed successfully
        """
        elapsed = time.time() - self.start_time

        self.divider("📊  Flight Report")

        successful_steps = sum(1 for s in steps if s.get("success", False))
        failed_steps = len(steps) - successful_steps

        # ── Compact stats in a horizontal layout ──────────
        stats = Text(justify="center")
        stats.append("  🐾 Actions: ", style=Style(color=COLORS["muted"]))
        stats.append(str(len(steps)), style=Style(color=COLORS["text"], bold=True))
        stats.append("    ✓ Passed: ", style=Style(color=COLORS["muted"]))
        stats.append(str(successful_steps), style=Style(color=COLORS["success"], bold=True))
        stats.append("    ✗ Failed: ", style=Style(color=COLORS["muted"]))
        stats.append(str(failed_steps), style=Style(color=COLORS["error"], bold=True))
        stats.append("    ⏱ Time: ", style=Style(color=COLORS["muted"]))
        stats.append(f"{elapsed:.1f}s", style=Style(color=COLORS["text"], bold=True))

        self.console.print(Align.center(stats))
        self.console.print()

        # ── Detailed steps table ──────────────────────────
        table = Table(
            box=box.SIMPLE,
            header_style=Style(color=COLORS["accent"], bold=True),
            border_style=COLORS["dim"],
            show_lines=False,
            expand=True,
            pad_edge=True,
            padding=(0, 1),
        )

        table.add_column("#", style=Style(bold=True, color=COLORS["dim"]), width=4, justify="right")
        table.add_column("Action", style=Style(bold=True, color=COLORS["primary"]), width=20)
        table.add_column("Reasoning", style=Style(color=COLORS["reasoning"]), ratio=3)
        table.add_column("", width=3, justify="center")  # status icon

        for step in steps:
            icon = TOOL_ICONS.get(step["tool"], "🐾")

            if step.get("success"):
                status_text = Text("✓", style=Style(color=COLORS["success"], bold=True))
            else:
                status_text = Text("✗", style=Style(color=COLORS["error"], bold=True))

            reasoning = step.get("reasoning", "")
            if len(reasoning) > 60:
                reasoning = reasoning[:57] + "..."

            table.add_row(
                str(step["step"]),
                f"{icon}  {step['tool']}",
                reasoning,
                status_text,
            )

        self.console.print(table)
        self.console.print()

        # ── Final status banner ───────────────────────────
        if success:
            msg = Text()
            msg.append("  ✨  ", style="bold")
            msg.append("Mission Complete", style=Style(color=COLORS["success"], bold=True))
            msg.append("  —  KittyPilot has landed safely!", style=Style(color=COLORS["text"]))
            msg.append("  ✨  ", style="bold")
            border = COLORS["success"]
        else:
            msg = Text()
            msg.append("  🐱  ", style="bold")
            msg.append("Flight Ended", style=Style(color=COLORS["warning"], bold=True))
            msg.append("  —  max steps reached or error encountered.", style=Style(color=COLORS["text"]))
            border = COLORS["warning"]

        final_panel = Panel(
            Align.center(msg),
            border_style=border,
            box=box.HEAVY,
            padding=(1, 2),
        )
        self.console.print(final_panel)
        self.console.print()
