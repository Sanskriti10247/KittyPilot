"""
KittyPilot Browser Automation Tools
═══════════════════════════════════

Provides the browser control capabilities using Playwright.
Each tool is built as a modular component invoked by the KittyPilot reasoning loop.

Tools Implemented:
    take_screenshot     - Capture the current page screenshot
    open_browser        - Launch a Chromium instance with anti-detection features
    navigate_to_url     - Load a target URL and wait for DOM load
    click_on_screen     - Click at specific viewport coordinates
    send_keys           - Type text input to the currently active element
    scroll              - Scroll the page viewport in vertical directions
    double_click        - Perform a double-click on target coordinates
"""

import time
from pathlib import Path
from dataclasses import dataclass
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext


@dataclass
class ToolResult:
    """Standardized result object returned by every browser tool.

    Attributes:
        success:     Whether the tool executed without errors
        tool:        Name of the tool that was executed
        message:     Human-readable result description
        data:        Optional extra data (e.g., screenshot path)
        duration_ms: Execution time in milliseconds
    """
    success: bool
    tool: str
    message: str
    data: dict = None
    duration_ms: float = 0.0


class BrowserTools:
    """Playwright-based browser automation toolkit.

    Manages a single browser instance and provides all seven
    required automation tools. Designed for use by the AI agent's
    reasoning loop.

    Usage:
        tools = BrowserTools(viewport_width=1280, viewport_height=720)
        tools.open_browser()
        tools.navigate_to_url("https://example.com")
        result = tools.take_screenshot(save_dir="screenshots/")
        tools.close()

    Args:
        viewport_width:  Browser viewport width in pixels
        viewport_height: Browser viewport height in pixels
        headless:        Run browser without visible window
    """

    def __init__(self, viewport_width: int = 1280, viewport_height: int = 720,
                 headless: bool = False):
        self.viewport_width = viewport_width
        self.viewport_height = viewport_height
        self.headless = headless

        # Playwright objects — initialized by open_browser()
        self._playwright = None
        self._browser: Browser = None
        self._context: BrowserContext = None
        self._page: Page = None

        # Screenshot counter for unique filenames
        self._screenshot_count = 0

    # ═══════════════════════════════════════════════════════
    #  TOOL 1: open_browser
    # ═══════════════════════════════════════════════════════

    def open_browser(self) -> ToolResult:
        """Launch a Chromium browser instance via Playwright.

        Creates a new browser context with the configured viewport
        dimensions. Only one browser can be open at a time.

        Returns:
            ToolResult with success status and browser details
        """
        start = time.time()
        try:
            self._playwright = sync_playwright().start()
            self._browser = self._playwright.chromium.launch(
                headless=self.headless,
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-first-run",
                    "--no-default-browser-check",
                ]
            )
            self._context = self._browser.new_context(
                viewport={
                    "width": self.viewport_width,
                    "height": self.viewport_height,
                },
                user_agent=(
                    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                ),
            )
            self._page = self._context.new_page()

            return ToolResult(
                success=True,
                tool="open_browser",
                message=(
                    f"Browser launched (Chromium, "
                    f"{self.viewport_width}×{self.viewport_height}, "
                    f"headless={self.headless})"
                ),
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="open_browser",
                message=f"Failed to launch browser: {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  TOOL 2: navigate_to_url
    # ═══════════════════════════════════════════════════════

    def navigate_to_url(self, url: str) -> ToolResult:
        """Navigate the browser to a specific URL.

        Waits for the page to reach 'domcontentloaded' state
        with a 30-second timeout.

        Args:
            url: The URL to navigate to

        Returns:
            ToolResult with navigation status
        """
        start = time.time()
        try:
            self._ensure_browser()
            self._page.goto(url, wait_until="domcontentloaded", timeout=30000)
            # Additional wait for dynamic content to render
            self._page.wait_for_timeout(2000)

            return ToolResult(
                success=True,
                tool="navigate_to_url",
                message=f"Navigated to {url}",
                data={"url": url, "title": self._page.title()},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="navigate_to_url",
                message=f"Navigation failed: {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  TOOL 3: take_screenshot
    # ═══════════════════════════════════════════════════════

    def take_screenshot(self, save_dir: str = "screenshots") -> ToolResult:
        """Capture a screenshot of the current browser viewport.

        Screenshots are saved as PNG files with incrementing names
        (step_001.png, step_002.png, etc.) in the specified directory.
        The screenshot is optimized and resized using Pillow.

        Args:
            save_dir: Directory path for saving screenshots

        Returns:
            ToolResult with screenshot file path in data
        """
        start = time.time()
        try:
            self._ensure_browser()
            self._screenshot_count += 1

            # Ensure output directory exists
            save_path = Path(save_dir)
            save_path.mkdir(parents=True, exist_ok=True)

            filename = save_path / f"step_{self._screenshot_count:03d}.png"
            self._page.screenshot(path=str(filename))

            # Optimize and resize screenshot using Pillow to increase efficiency
            try:
                from PIL import Image
                with Image.open(filename) as img:
                    max_width = 1024
                    if img.width > max_width:
                        ratio = max_width / float(img.width)
                        new_height = int(float(img.height) * ratio)
                        img_resized = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                        img_resized.save(filename, optimize=True)
            except Exception:
                pass  # Fallback to saving raw screenshot if Pillow fails or isn't installed

            return ToolResult(
                success=True,
                tool="take_screenshot",
                message=f"Screenshot captured → {filename}",
                data={"path": str(filename)},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="take_screenshot",
                message=f"Screenshot failed: {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    def get_interactive_elements(self) -> list[dict]:
        """Extract all visible interactive elements on the current page.

        Runs a client-side JavaScript script to find all buttons, inputs, links,
        textareas, and other interactable components with their center coordinates.

        Returns:
            List of dictionaries representing visible interactable elements.
        """
        try:
            self._ensure_browser()

            js_script = """
            () => {
                const elements = [];
                const candidates = document.querySelectorAll(
                    'a, button, input, select, textarea, [role="button"], [role="link"], [role="checkbox"], [role="radio"], [role="textbox"], [role="combobox"], [contenteditable="true"]'
                );

                let idCounter = 1;
                candidates.forEach(el => {
                    const style = window.getComputedStyle(el);
                    if (style.display === 'none' || style.visibility === 'hidden' || parseFloat(style.opacity) === 0) {
                        return;
                    }

                    const rect = el.getBoundingClientRect();
                    if (rect.width === 0 || rect.height === 0) {
                        return;
                    }

                    // Check if it's within the viewport
                    if (rect.bottom < 0 || rect.right < 0 || rect.top > window.innerHeight || rect.left > window.innerWidth) {
                        return;
                    }

                    const tag = el.tagName.toLowerCase();
                    const type = el.getAttribute('type') || '';
                    const text = (el.innerText || el.textContent || '').trim().substring(0, 80);
                    const placeholder = el.getAttribute('placeholder') || '';
                    const name = el.getAttribute('name') || '';
                    const ariaLabel = el.getAttribute('aria-label') || '';
                    const elementId = el.getAttribute('id') || '';

                    const x = Math.round(rect.left + rect.width / 2);
                    const y = Math.round(rect.top + rect.height / 2);

                    elements.push({
                        "id": idCounter++,
                        "tag": tag,
                        "type": type,
                        "text": text,
                        "placeholder": placeholder,
                        "name": name,
                        "aria_label": ariaLabel,
                        "html_id": elementId,
                        "x": x,
                        "y": y,
                        "width": Math.round(rect.width),
                        "height": Math.round(rect.height)
                    });
                });
                return elements;
            }
            """
            elements = self._page.evaluate(js_script)
            return elements
        except Exception:
            return []

    def save_page_source(self, step_num: int, save_dir: str) -> str:
        """Save the HTML source code of the current page.

        Args:
            step_num: Current step number
            save_dir: Directory path for saving HTML files

        Returns:
            Path to the saved HTML file, or empty string on failure
        """
        try:
            self._ensure_browser()
            save_path = Path(save_dir)
            save_path.mkdir(parents=True, exist_ok=True)

            filename = save_path / f"step_{step_num:03d}.html"
            content = self._page.content()
            filename.write_text(content, encoding="utf-8")
            return str(filename)
        except Exception:
            return ""


    # ═══════════════════════════════════════════════════════
    #  TOOL 4: click_on_screen
    # ═══════════════════════════════════════════════════════

    def click_on_screen(self, x: int, y: int) -> ToolResult:
        """Perform a single mouse click at the specified coordinates.

        Coordinates are relative to the browser viewport (0,0 = top-left).
        Includes a small delay after clicking to allow page reactions.

        Args:
            x: Horizontal pixel coordinate
            y: Vertical pixel coordinate

        Returns:
            ToolResult with click confirmation
        """
        start = time.time()
        try:
            self._ensure_browser()
            self._page.mouse.click(x, y)
            # Wait for any UI reaction (dropdown, focus, etc.)
            self._page.wait_for_timeout(500)

            return ToolResult(
                success=True,
                tool="click_on_screen",
                message=f"Clicked at ({x}, {y})",
                data={"x": x, "y": y},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="click_on_screen",
                message=f"Click failed at ({x}, {y}): {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  TOOL 5: send_keys
    # ═══════════════════════════════════════════════════════

    def send_keys(self, text: str) -> ToolResult:
        """Type text into the currently focused element.

        Uses Playwright's keyboard.type() for realistic character-by-
        character input with a small delay between keystrokes.

        Args:
            text: The text string to type

        Returns:
            ToolResult with typing confirmation
        """
        start = time.time()
        try:
            self._ensure_browser()
            self._page.keyboard.type(text, delay=50)
            # Brief pause after typing
            self._page.wait_for_timeout(300)

            return ToolResult(
                success=True,
                tool="send_keys",
                message=f"Typed: '{text}'",
                data={"text": text, "length": len(text)},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="send_keys",
                message=f"Typing failed: {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  TOOL 6: scroll
    # ═══════════════════════════════════════════════════════

    def scroll(self, direction: str = "down", amount: int = 3) -> ToolResult:
        """Scroll the page in the specified direction.

        Uses mouse wheel scrolling. Each scroll unit is approximately
        100 pixels.

        Args:
            direction: Scroll direction — "up" or "down"
            amount:    Number of scroll units (1 unit ≈ 100px)

        Returns:
            ToolResult with scroll confirmation
        """
        start = time.time()
        try:
            self._ensure_browser()
            # Calculate pixel delta (negative = scroll up)
            delta = amount * 100
            if direction.lower() == "up":
                delta = -delta

            self._page.mouse.wheel(0, delta)
            # Wait for scroll-triggered content to load
            self._page.wait_for_timeout(800)

            return ToolResult(
                success=True,
                tool="scroll",
                message=f"Scrolled {direction} by {amount} units ({abs(delta)}px)",
                data={"direction": direction, "amount": amount, "pixels": abs(delta)},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="scroll",
                message=f"Scroll failed: {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  TOOL 7: double_click
    # ═══════════════════════════════════════════════════════

    def double_click(self, x: int, y: int) -> ToolResult:
        """Perform a double-click at the specified coordinates.

        Useful for selecting text or triggering double-click handlers.

        Args:
            x: Horizontal pixel coordinate
            y: Vertical pixel coordinate

        Returns:
            ToolResult with double-click confirmation
        """
        start = time.time()
        try:
            self._ensure_browser()
            self._page.mouse.dblclick(x, y)
            self._page.wait_for_timeout(500)

            return ToolResult(
                success=True,
                tool="double_click",
                message=f"Double-clicked at ({x}, {y})",
                data={"x": x, "y": y},
                duration_ms=(time.time() - start) * 1000,
            )

        except Exception as e:
            return ToolResult(
                success=False,
                tool="double_click",
                message=f"Double-click failed at ({x}, {y}): {str(e)}",
                duration_ms=(time.time() - start) * 1000,
            )

    # ═══════════════════════════════════════════════════════
    #  Internal Helpers
    # ═══════════════════════════════════════════════════════

    def _ensure_browser(self):
        """Verify that the browser is initialized and ready.

        Raises:
            RuntimeError: If the browser hasn't been opened yet
        """
        if self._page is None:
            raise RuntimeError(
                "Browser not initialized. Call open_browser() first."
            )

    def close(self):
        """Gracefully close the browser and clean up Playwright resources."""
        try:
            if self._context:
                self._context.close()
            if self._browser:
                self._browser.close()
            if self._playwright:
                self._playwright.stop()
        except Exception:
            pass  # Suppress errors during cleanup

    def __del__(self):
        """Ensure cleanup on garbage collection."""
        self.close()
