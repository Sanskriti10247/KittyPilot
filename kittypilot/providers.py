"""
KittyPilot AI Providers Module
══════════════════════════════

Implements a unified interface for calling different LLM providers.
Supports Google Gemini (via google-genai SDK) and Hugging Face models
like Gemma 4 31B IT (via huggingface_hub InferenceClient).
"""

from abc import ABC, abstractmethod
from pathlib import Path
from google import genai
from google.genai import types
from huggingface_hub import InferenceClient

from .config import AgentConfig


class AIProvider(ABC):
    """Abstract base class for AI providers used by the KittyPilot assistant."""

    @abstractmethod
    def generate_action(
        self, system_prompt: str, user_message: str, screenshot_path: str = None
    ) -> str:
        """Send prompts and optional screenshot to the model and return response text.

        Args:
            system_prompt:   Instructions outlining role and constraints
            user_message:    Current step context, history, and page status
            screenshot_path: Path to the current step screenshot (optional)

        Returns:
            str: Raw text response from the model (should contain JSON)
        """
        pass


class GeminiProvider(AIProvider):
    """Google Gemini AI provider supporting both text and vision inputs."""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.client = genai.Client(api_key=config.gemini_api_key)

    def generate_action(
        self, system_prompt: str, user_message: str, screenshot_path: str = None
    ) -> str:
        contents = [types.Part.from_text(text=user_message)]

        if screenshot_path and Path(screenshot_path).exists():
            with open(screenshot_path, "rb") as f:
                image_data = f.read()
            contents.append(types.Part.from_bytes(data=image_data, mime_type="image/png"))

        response = self.client.models.generate_content(
            model=self.config.gemini_model,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.2,
                max_output_tokens=1024,
            ),
        )
        return response.text.strip()


class HuggingFaceProvider(AIProvider):
    """Hugging Face API provider supporting models like Gemma 2/3/4 via Inference API.

    Currently optimized for text-based reasoning on Gemma models.
    """

    def __init__(self, config: AgentConfig):
        self.config = config
        self.client = InferenceClient(
            model=config.hf_model_id,
            token=config.hf_token,
        )

    def generate_action(
        self, system_prompt: str, user_message: str, screenshot_path: str = None
    ) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ]

        response = self.client.chat_completion(
            messages=messages,
            max_tokens=1024,
            temperature=0.2,
        )
        return response.choices[0].message.content.strip()


def get_provider(config: AgentConfig) -> AIProvider:
    """Factory function to instantiate the configured AI provider.

    Args:
        config: Loaded AgentConfig

    Returns:
        AIProvider: Initialized provider instance
    """
    if config.llm_provider == "huggingface":
        return HuggingFaceProvider(config)
    return GeminiProvider(config)
