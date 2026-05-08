import os
from typing import Dict, List

import openai

from src.config import MODEL


class ChatSession:
    """
    Wrapper around an OpenAI Chat Completions conversation.

    Each agent owns one ChatSession.
    The StoryTeller keeps its session state across revisions.
    The Judge is recreated each round in the pipeline for stateless evaluation.
    """

    def __init__(self, system_prompt: str, name: str):
        self.name = name
        self.messages: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt}
        ]

    def ask(
        self,
        user_message: str,
        max_tokens: int = 3000,
        temperature: float = 0.7,
    ) -> str:
        self.messages.append({"role": "user", "content": user_message})

        response = call_model(
            messages=self.messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )

        self.messages.append({"role": "assistant", "content": response})
        return response


def call_model(
    messages: List[Dict[str, str]],
    max_tokens: int = 3000,
    temperature: float = 0.7,
) -> str:
    openai.api_key = os.getenv("OPENAI_API_KEY")

    if not openai.api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. "
            "Run: export OPENAI_API_KEY='your_key_here'"
        )

    resp = openai.ChatCompletion.create(
        model=MODEL,  # Assignment says not to change this model.
        messages=messages,
        stream=False,
        max_tokens=max_tokens,
        temperature=temperature,
    )

    return resp.choices[0].message["content"]  # type: ignore


