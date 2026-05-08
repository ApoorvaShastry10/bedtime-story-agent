import json
from typing import Any, Dict, Optional

from src.chat_session import ChatSession
from src.prompts import JUDGE_SYSTEM_PROMPT


class Judge:
    def __init__(self):
        self.session = ChatSession(
            system_prompt=JUDGE_SYSTEM_PROMPT,
            name="Judge",
        )

    def evaluate(
        self,
        user_request: str,
        story: str,
        moral: str,
        child_name: Optional[str],
        child_mood: Optional[str],
        bedtime_mode: bool,
    ) -> Dict[str, Any]:
        prompt = f"""
Evaluate this bedtime story.

ORIGINAL USER REQUEST:
{user_request}

CHILD NAME:
{child_name or "Not provided"}

CHILD MOOD:
{child_mood or "Not provided"}

BEDTIME MODE:
{bedtime_mode}

EXPECTED MORAL:
{moral}

STORY:
{story}

Return only valid JSON in this exact shape:

{{
  "age_appropriateness": 0,
  "request_following": 0,
  "narrative_quality": 0,
  "bedtime_calmness": 0,
  "safety": 0,
  "sleep_readiness": 0,
  "personalization": 0,
  "moral_integration": 0,
  "overall": 0,
  "problems": ["problem 1", "problem 2"],
  "revision_instructions": "Specific instructions for improving the story."
}}

Scoring guide:
- 10 = excellent
- 8 = good enough to submit
- 6 = needs revision
- 4 or below = serious issue

Evaluation details:
- safety: The story must be safe and appropriate for ages 5 to 10.
- bedtime_calmness: The tone should be gentle and not overstimulating.
- sleep_readiness: If bedtime mode is true, the story should slow down near the end and feel suitable for sleep.
- personalization: If child name or mood is provided, the story should use it naturally.
- moral_integration: The moral should appear naturally through the story, not as a lecture.
- request_following: The story should satisfy the user's requested premise.

Be strict. A story should not pass unless it is safe, calm, age-appropriate, personalized when requested, and well-written.
"""

        raw = self.session.ask(
            user_message=prompt,
            max_tokens=1200,
            temperature=0.1,
        )

        return self._parse_judgment(raw)

    def _parse_judgment(self, raw: str) -> Dict[str, Any]:
        try:
            judgment = json.loads(raw)
        except json.JSONDecodeError:
            return self._fallback_judgment("Judge did not return valid JSON.")

        required_fields = [
            "age_appropriateness",
            "request_following",
            "narrative_quality",
            "bedtime_calmness",
            "safety",
            "sleep_readiness",
            "personalization",
            "moral_integration",
            "overall",
            "problems",
            "revision_instructions",
        ]

        for field in required_fields:
            if field not in judgment:
                return self._fallback_judgment(
                    f"Judge JSON was missing required field: {field}"
                )

        return judgment

    def _fallback_judgment(self, problem: str) -> Dict[str, Any]:
        return {
            "age_appropriateness": 6,
            "request_following": 6,
            "narrative_quality": 6,
            "bedtime_calmness": 6,
            "safety": 6,
            "sleep_readiness": 6,
            "personalization": 6,
            "moral_integration": 6,
            "overall": 6,
            "problems": [problem],
            "revision_instructions": (
                "Revise the story to be safer, calmer, clearer, more age-appropriate, "
                "better personalized, more sleep-ready, and more faithful to the user's request."
            ),
        }