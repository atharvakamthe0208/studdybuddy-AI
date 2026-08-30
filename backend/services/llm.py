"""
Thin wrapper around the Gemini chat model.

Every agent goes through this single function so there is exactly one
place that knows how to talk to the LLM. Agents themselves only deal
with prompts and plain strings.
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Load variables from backend/.env
load_dotenv()

_model = None


class LLMConfigurationError(Exception):
    """Raised when the LLM cannot be configured (e.g. missing API key)."""


class LLMRequestError(Exception):
    """Raised when a call to the LLM fails."""


def _get_model() -> ChatGoogleGenerativeAI:
    """Create and cache the Gemini model."""
    global _model

    if _model is not None:
        return _model

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise LLMConfigurationError(
            "GOOGLE_API_KEY is not set. Add it to backend/.env before "
            "starting the server."
        )

    _model = ChatGoogleGenerativeAI(
        model="gemini-3.6-flash",
        temperature=0.4,
        google_api_key=api_key,
    )

    return _model


def call_llm(system_prompt: str, user_input: str) -> str:
    """
    Send a single system + user turn to Gemini and return only the
    actual text response.

    Gemini/LangChain may return response.content as either:
        1. A plain string
        2. A list of content blocks such as:
           [{"type": "text", "text": "Hello"}]

    This function normalizes both formats into a plain string so that
    the rest of the application only has to deal with normal text.
    """

    model = _get_model()

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input),
    ]

    try:
        response = model.invoke(messages)
    except Exception as exc:  # noqa: BLE001
        raise LLMRequestError(f"Gemini request failed: {exc}") from exc

    content = response.content

    if not content:
        raise LLMRequestError("Gemini returned an empty response.")

    # Case 1: Gemini returned a normal string.
    if isinstance(content, str):
        text = content

    # Case 2: Gemini returned content blocks.
    elif isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict):
                # Example:
                # {"type": "text", "text": "Hello"}
                if block.get("type") == "text" and block.get("text"):
                    text_parts.append(block["text"])

            elif isinstance(block, str):
                text_parts.append(block)

        text = "\n".join(text_parts)

    # Fallback for unexpected content types.
    else:
        text = str(content)

    if not text.strip():
        raise LLMRequestError("Gemini returned an empty response.")

    return text.strip()