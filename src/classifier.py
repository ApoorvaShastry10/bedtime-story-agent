from src.chat_session import call_model
from src.config import ALLOWED_CATEGORIES
from src.prompts import CLASSIFIER_SYSTEM_PROMPT


class RequestClassifier:
    def classify(self, user_request: str) -> str:
        messages = [
            {"role": "system", "content": CLASSIFIER_SYSTEM_PROMPT},
            {"role": "user", "content": user_request},
        ]

        raw_category = call_model(
            messages=messages,
            max_tokens=30,
            temperature=0.1,
        ).strip()

        if raw_category in ALLOWED_CATEGORIES:
            return raw_category

        return "general"